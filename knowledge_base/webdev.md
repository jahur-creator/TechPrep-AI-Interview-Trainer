# Web Development

## Q: What is semantic HTML and why does it matter?
- id: web-01
- difficulty: easy
- keywords: header, nav, article, section, footer, meaning, accessibility, SEO, screen readers, div
**Model answer:** Semantic HTML uses elements such as header, nav, main, article, section and footer that describe the meaning of the content rather than generic div tags. It improves accessibility for screen readers, helps search engines understand the page, and makes code easier to maintain.

## Q: Explain the CSS box model.
- id: web-02
- difficulty: easy
- keywords: content, padding, border, margin, box-sizing, border-box, width, height, spacing
**Model answer:** Every element is a box made of content, padding around the content, a border, and margin outside the border. By default width applies only to the content, so padding and border add to the total size. Setting box-sizing: border-box includes padding and border in the width, which makes layouts easier to control.

## Q: What is the difference between GET and POST requests?
- id: web-03
- difficulty: easy
- keywords: URL, query string, body, idempotent, retrieve, send data, cache, secure, sensitive, bookmark
**Model answer:** GET requests retrieve data, send parameters in the URL query string, are idempotent, can be cached and bookmarked, and should not be used for sensitive data. POST sends data in the request body to create or change a resource, is not idempotent, is not cached by default, and is used for forms and logins.

## Q: What is the difference between == and === in JavaScript?
- id: web-04
- difficulty: easy
- keywords: type coercion, strict, loose, value, type, equality, converts, NaN
**Model answer:** == is loose equality and converts types before comparing, so 0 == "0" is true. === is strict equality and compares both value and type without conversion, so 0 === "0" is false. Using === is recommended to avoid surprising coercion bugs.

## Q: What is a REST API and what are its main principles?
- id: web-05
- difficulty: medium
- keywords: stateless, resource, HTTP methods, GET, POST, PUT, DELETE, JSON, URL, client server, status codes
**Model answer:** REST is an architectural style where resources are identified by URLs and manipulated with standard HTTP methods: GET to read, POST to create, PUT or PATCH to update and DELETE to remove. It is stateless, so each request carries all needed information, uses a client-server separation, returns representations such as JSON, and uses status codes like 200, 404 and 500.

## Q: Explain closures in JavaScript.
- id: web-06
- difficulty: medium
- keywords: inner function, outer function, scope, remembers, variables, lexical, private, counter, callback
**Model answer:** A closure is an inner function that remembers and can access variables from its outer function's scope even after the outer function has finished running. It is based on lexical scoping and is used for data privacy, counters, callbacks and function factories.

## Q: What is the difference between cookies, localStorage and sessionStorage?
- id: web-07
- difficulty: medium
- keywords: server, 5MB, 4KB, expiry, tab, persist, browser, client side, session, sent with every request
**Model answer:** Cookies are about 4KB, can have an expiry, and are sent to the server with every request, so they suit sessions and authentication. localStorage holds around 5MB, persists until cleared and stays on the client. sessionStorage is similar but is cleared when the tab is closed.

## Q: What is CORS and why does the browser enforce it?
- id: web-08
- difficulty: hard
- keywords: cross-origin, same-origin policy, origin, header, Access-Control-Allow-Origin, preflight, OPTIONS, security, browser, server
**Model answer:** CORS, cross-origin resource sharing, is a browser mechanism that relaxes the same-origin policy. A page may call another origin only if that server allows it with headers such as Access-Control-Allow-Origin. For non-simple requests the browser sends a preflight OPTIONS request first. It exists to stop malicious sites from reading data from other sites using the user's credentials.
