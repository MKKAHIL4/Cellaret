# Frontend Architecture

## 1. OverView
Cellaret will use Django to manage both the frontend and backend of the application.

The frontend will be developed using HTML, CSS, JavaScript, and Django Template Language.

A separate frontend framework such as React will not be used.

## 2. FrontEnd Technologies
| Technology | Purpose | 
|---|---|
| HTML5 | Structure of web  pages |
| CSS3 | Styling and responsive layouts |
| JavaScript | Interactive user interface elements |
| Django Templates | Dynamic HTML rendering |
| Django forms | Form creation and validation |
| Django static files | Manage CSS, JavaScript, and Images |

## 3. Django templates

Django template language will generate dynamic pages using information provided by Django views.

Templates will be responsible for displaying:
- Beverage catalog
- Product details
- User registration and login
- User dashboard
- Personal cellars
- Bottle management
- Subscription Information
- Sommelier conversations
- Administration pages

## 4. Template Organization
templates will be organized to support reusable layouts and consistent page structure.

Proposed structure:
templates/
|── base.html
|── home.html
|──registration/
|    |──login.html
|    |register.html
|──products/
|    |──products_list.html
|    |product_detail.html
|──cellar
|    |──cellar_list.html
|    |──cellar_detail.html
|    |bottle_detail.html
|──subscriptions/
    |──subscription.html
    |  conversations.html  

The base template will provide the shared structure, navigation, and footer.
Other templates will extend it to avoid repeating common HTML.

## 5. Styling and static files
CSS files will control the application's visual appearance.
JavaScript files will provide additional frontend interactions where required.
Static files will be organized separately from templates.

Proposed Structure:
    static/
    |──css/
    |    |──style.css
    |──js/
    |    |──main.js
    |──images/
        |img1.jpg
The interface will follow a consistent design system and support desktop, tablet, and mobile screens.

## 6. Forms and user Interaction
Django Forms will handle user input and validation 

Examples include:
- Registration and login forms.
- Product Search.
- Cellar creation.
- Bottle Addition and removal.
- Personal Notes.
- Product report Error.
- Subscription management.

JavaScript may be used for client-side interactions,
but important validation and permission checks will also be performed on the server.

## 7. Navigation and User Experience
The interface will provide navigation based on the user's access level.

- Visitors cn browse the public catalog
- Registered users can access their personal cellars.
- Subscribers can access subscription features.
-Administrators can access management functions.

##8. Responsive Design
Cellaret will use responsive CSS to support different screen sizes.

The interface will adapt to :
- Desktop computers
- Tablets
- Mobile phones

The layout will maintain readable text, accessible controls, and usable navigation across supported devices.

## 9. Accessibility

The frontend will follow accessibility practices based on WCAG 2.1 AA guidelines.

This includes:
- Sufficient text and background contrast.
- Semantic HTML Elements.
- Keyboard-accessible navigation.
- Descriptive labels for form fields.
- Alternative text for meaningful images.
- Clear focus indicators.
- Readable typography.

## 10. Architectural Decision
Django templates will be used instead of react or another separate frontend framework.

This approach keeps frontend development within the django project and allows templates to communicate directly.

It also reduces the complexity maintaining separate frontend and backend applications.

## 11. Conclusion
Cellaret's frontend will be built using Django Templates, HTML, CSS, and JavaScript.

Django will generate pages, process forms, and provide the data required by the template.
This approach provides a simple maintainable frontend architecture without requiring React.


