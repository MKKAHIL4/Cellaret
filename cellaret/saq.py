""" Server side adapter for the SAQ Adobe catalog GraphQL end point.."""

from decimal import Decimal, InvalidOperation
import re 

import requests
from django.conf import settings
from django.utils.html import strip_tags

PRODUCT_SEARCH_QUERY = """
query GenericSearch($phrase: String!, $pageSize: Int!, $currentPage: Int!){
    productSearch(
        phrase: $phrase,
        page_size: $pageSize
        current_page: $currentPage
        ) {
        total_count
        page_info {
            current_page
            page_size
            total_pages
            }
            items {
                productView {
                    id
                    sku
                    name
                    description
                    shortDescription
                    url
                    inStock
                    images(roles: []) {
                        url
                        label
                        roles
                    }
                    attributes(roles: []) {
                        name
                        label
                        value
                    }
                    ... on SimpleProductView {
                        price {
                            regular { amount { value currency }}
                            final {amount { value currency }}
                        }
                    }
                }
            }
        }
    }
    """

class SAQError(Exception):
    """Raised when SAQ is unavailable or returns an unexpected response."""

def saq_is_configured():
    required_values =(
        settings.SAQ_API_KEY,
        settings.SAQ_ENVIRONMENT_ID,
        settings.SAQ_CUSTOMER_GROUP,
        settings.SAQ_STORE_CODE,
        settings.SAQ_STORE_VIEW_CODE,
        settings.SAQ_WEBSITE_CODE,
    )
    return all(required_values)

def headers():
    return {
        "Content-Type": "application/json",
        "x-api-key": settings.SAQ_API_KEY,
        "magento-Customer-Group": settings.SAQ_CUSTOMER_GROUP,
        "magento-environment-id": settings.SAQ_ENVIRONMENT_ID,
        "magento-store-code": settings.SAQ_STORE_CODE,
        "magento-store-view-code": settings.SAQ_STORE_VIEW_CODE,
        "magento-website-code": settings.SAQ_WEBSITE_CODE,
    }

def _attribute_value(attributes, *possible_names):
    wanted_names ={name.casefold() for name in possible_names}
    for attribute in attributes or []:
        name = str(attribute.get("name") or attribute.get("label") or "").casefold()
        if name in wanted_names:
            value = attribute.get("value")
            if isinstance(value, list):
                return " , ".join(str(item) for item in value)
            return str(value or "")    
    return ""

def _category_from_identity(identity):
    identity = (identity or "").casefold()

    if any(term in identity for term in ("sans alcool", "non-alcoholic", "non alcool")):
        return "Non-alcoholic"
    if any(term in identity for term in ("vine", "wine", "champagne")):
        return "Wine"
    if any(term in identity for term in ("bière", "biere", "beer")):
        return "beer"
    if any(
        term in identity
        for term in (
            "spiritueux",
            "whiskey",
            "whisky",
            "vodka",
            "gin",
            "rhum",
            "rum",
            "tequila",
            "brandy",
            "cognac",
            "liqueur",
        )
    ):
        return "Spirits"
    return "Other"
def _clean_description(value):
    plain_text = strip_tags(value or "")
    return re.sub(r"\s+", " ", plain_text).strip()

def normalize_product(product_view):
    """Convert the provider response into the fields used by Cellaret."""
    
    price = product_view.get("price") or {}

    price_data = (
        price.get("final")
        or price.get("regular")
        or {}
    )

    amount = price_data.get("amount") or {}
    images = product_view.get("images") or []
    attributes = product_view.get("attributes") or []

    try:
        price= (
            Decimal(str(amount["value"]))
            if amount.get("value") is not None
            else None
        )
    except (InvalidOperation, TypeError, ValueError):
        price = None 
    
    identity =_attribute_value(
        attributes,
        "identite_produit",
        "product identity",
        "product type",
    )
    description =(
        product_view.get("description")
        or product_view.get("shortDescription")
        or _attribute_value(attributes, "argumentaire_vente_externe")
    )

    return {
        "saq_product_id": str(product_view.get("sku") or product_view.get("id") or ""),
        "name": str(product_view.get("name") or "Untitled SAQ Product"),
        "description": _clean_description(description),
        "image_url": str(images[0].get("url") or "") if images else "",
        "saq_product_url": str(product_view.get("url") or ""),
        "price": price,
        "currency": str(amount.get("currency") or "CAD"),
        "category": _category_from_identity(identity),
        "country": _attribute_value(
            attributes,
            "pays_origine",
            "country",
            "origin",
            "country of origin",
        ),
        "region": _attribute_value(
            attributes,
            "region_origine",
            "region",
            "wine region",
        ),
        "producer": _attribute_value(
            attributes,
            "nom_producteur",
            "manufacturer",
            "producer",
            "brand",
        ),
        "grape_or_style": _attribute_value(
            attributes,
            "cepage",
            "cepage_text",
            "grape",
            "varietal",
            "style",
            "type_spiritueux",
        ),
        "taste_tags": _attribute_value(
            attributes,
            "pastille_gout",
            "aromate",
            "portrait_arome",
            "portrait_corps",
            "portrait_bouche",
            "tasting notes",
        ),
        "alcohol_percentage": _attribute_value(
            attributes,
            "percentage_alcool_par_volume",
            "alcohol",
            "alcohol percentage",
            "abv",
        ),
        "bottle_size_ml": _attribute_value(
            attributes,
            "format_contenant_ml",
            "volume",
            "size",
            "bottle size",
        ),
        "vintage": _attribute_value(
            attributes,
            "millesime_produit",
            "vintage",
            
        ),
    }       
def search_saq_products(phrase, page=1, page_size=12):
    """Search SAQ using its generic productSearch GraphQl operation."""                
    if not saq_is_configured():
        raise SAQError(
            "SAQ Live search is not configured. Add the SAQ credentials "
            "to your local .env file."
        )

    payload = {
        "operationName": "GenericSearch",
        "query": PRODUCT_SEARCH_QUERY,
        "variables": {
            "phrase": phrase,
            "pageSize": page_size,
            "currentPage": page,
        },

    }
       
    try:
        response = requests.post(
            settings.SAQ_GRAPHQL_URL,
            headers=headers(),
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        result = response.json()
    except requests.RequestException as error:
        raise SAQError(
            "The SAQ Service could not be reached. Try Again later."
        ) from error
    except ValueError as error:
        raise SAQError(
            "The SAQ Service returned invalid response.") from error

    if result.get("errors"):
        message = result["errors"][0].get("message", "GraphQl request failed.")
        raise SAQError(f"SAQ GraphQl error: {message}")
    search_result = (result.get("data") or {}).get("productSearch")
    if not isinstance(search_result, dict):
        raise SAQError(
            "The SAQ response did not contain productSearch results.")

    products = []
    for item in search_result.get("items") or []:
        product_view = item.get("productView") or {}
        attributes = product_view.get("attributes") or []
        product_type = _attribute_value(attributes, "product_type").casefold()
        if product_type in {"cocktail", "recipe"}:
            continue
        if product_view.get("name"):
            products.append(normalize_product(product_view))  
    raw_page_info = search_result.get("page_info") or {}
    page_info = {}
    for field in ("current_page", "page_size", "total_pages"):
        try:
            page_info[field] = int(raw_page_info.get(field) or 0)
        except (TypeError, ValueError):
            page_info[field] = 0
    try:
        total_count = int(search_result.get("total_count", len(products)) or 0)
    except (TypeError, ValueError):
        total_count = len(products)

    return {
        "products": products,
        "total_count": total_count,
        "page_info": page_info,
    }

PRODUCT_BY_SKU_QUERY = """
query GetSAQProduct($sku: [String!]!) {
    products(skus: $skus) {
        __typename
        id
        sku
        name
        description
        url
        images(roles: []) { url label roles }
        attributes(roles: []) { name label value roles }
        ... on SimpleProductView {
            price {
                final { amount { value currency } }
                regular { amount { value currency } }
            }
        }
    }
}
"""                          
def fetch_saq_product(sku):
    """Retrieve one selected product by SKU before persisting locally."""
    if not saq_is_configured():
        raise SAQError("SAQ live search is not configured in the local .env file.")
    payload = {
        "operationName": "GetSAQProduct",
        "query": PRODUCT_BY_SKU_QUERY,
        "variables": {"skus": [sku]},
    }
    try:
        response = requests.post(
            settings.SAQ_GRAPHQL_URL,
            headers=_headers(),
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        result = response.json()
    except requests.RequestException as error:
        raise SAQError(
            "The SAQ service could not be reached. Try again later."
        ) from error 
    except ValueError as error:
        raise SAQError("The SAQ service returned an invalid response.") from error

    if result.get("errors"):
        message = result["errors"][0].get("message", "GraphQl request failed.")
        raise SAQError(f"SAQ GraphQL error: {message}")
    
    products = (result.get("data") or{}).get("products") or []
    selected = next((item for item in products if str(item.get("sku")) == sku), None)
    if selected is None:
        raise SAQError("SAQ did not return a product for that SKU.") 
    return normalize_product(selected)




        
        