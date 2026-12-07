// Proposed post-response tests; execute in Postman to record actual results.
const body = pm.response.json();
const product = body.data?.products?.[0];
const attrs = Object.fromEntries((product?.attributes || []).map(a => [a.name, a.value]));
pm.test("HTTP 200", () => pm.response.to.have.status(200));
pm.test("No GraphQL errors", () => pm.expect(body.errors || []).to.have.lengthOf(0));
pm.test("Product returned", () => pm.expect(product?.sku).to.eql("11582907"));
pm.test("Name", () => pm.expect(product?.name).to.be.a("string").and.not.empty);
pm.test("Liquor type", () => pm.expect(attrs.identite_produit).to.be.a("string").and.not.empty);
pm.test("Price and currency", () => {
  pm.expect(product?.price?.final?.amount?.value).to.be.a("number").and.at.least(0);
  pm.expect(product?.price?.final?.amount?.currency).to.eql("CAD");
});
pm.test("Image URL", () => pm.expect(product?.images?.[0]?.url).to.match(/^https:\/\//));
pm.test("Alcohol percentage", () => {
  pm.expect(attrs.pourcentage_alcool_par_volume).to.be.a("string").and.not.empty;
  pm.expect(Number(attrs.pourcentage_alcool_par_volume)).to.be.within(0,100);
});
pm.test("Volume", () => pm.expect(Number(attrs.format_contenant_ml)).to.be.above(0));
pm.test("Country and producer", () => {
  pm.expect(attrs.pays_origine).to.be.a("string").and.not.empty;
  pm.expect(attrs.nom_producteur).to.be.a("string").and.not.empty;
});
