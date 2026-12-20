
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from blogSiteApp.models import Article

article = Article.objects.get(
    slug="javascript-everything-you-need-to-get-started"
)

article.content = """
<h2>Introduction: What Is JavaScript?</h2>

<p>JavaScript is one of the most important programming languages in modern web development. It is primarily used to make websites interactive, dynamic, and responsive to user actions. While HTML provides the structure of a webpage and CSS controls its appearance, JavaScript provides the behaviour that makes a website function.</p>

<p>For example, imagine visiting an online shopping website. You click an Add to Cart button, and the shopping cart updates without reloading the entire page. You enter your email into a registration form and receive an error because the email is invalid. You click a navigation menu, and it opens. JavaScript makes these interactions possible.</p>

<p>JavaScript is also used beyond the browser. With technologies such as Node.js, developers can use it to build backend applications, APIs, command-line tools, and other software.</p>

<h2>1. Understanding How JavaScript Works</h2>

<p>JavaScript is commonly executed inside a JavaScript engine. Modern browsers contain engines that read and execute JavaScript code.</p>

<p>For example, Google Chrome uses the V8 JavaScript engine. When you write JavaScript inside an HTML document or link an external JavaScript file, the browser can execute that code.</p>

<p>Consider this simple example:</p>

<pre><code>console.log("Hello, World!");</code></pre>

<p>The browser executes the instruction and prints the message in the developer console.</p>

<p>JavaScript can also interact with the Document Object Model, commonly called the DOM. The DOM represents the structure of an HTML document as objects that JavaScript can access and modify.</p>

<h2>2. Setting Up Your JavaScript Development Environment</h2>

<p>You do not need complicated software to begin learning JavaScript. You need a code editor and a modern web browser.</p>

<ul>
<li><strong>Visual Studio Code:</strong> A popular code editor for writing and organizing JavaScript files.</li>
<li><strong>Google Chrome:</strong> A browser that provides developer tools for testing and debugging JavaScript.</li>
<li><strong>Node.js:</strong> A JavaScript runtime that allows you to execute JavaScript outside a browser.</li>
</ul>

<p>Create a folder for your project and create three files inside it: index.html, style.css, and script.js.</p>

<p>Your HTML file can look like this:</p>

<pre><code>&lt;!DOCTYPE html&gt;
&lt;html lang="en"&gt;
&lt;head&gt;
    &lt;meta charset="UTF-8"&gt;
    &lt;title&gt;My JavaScript Project&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;

    &lt;h1&gt;Learning JavaScript&lt;/h1&gt;

    &lt;script src="script.js"&gt;&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;</code></pre>

<p>Inside script.js, write:</p>

<pre><code>console.log("JavaScript is working!");</code></pre>

<p>Open the HTML file in your browser, open Developer Tools, and check the Console tab.</p>

<h2>3. Variables in JavaScript</h2>

<p>A variable is a named container used to store information. Instead of repeating a value throughout your program, you can store it inside a variable and reuse it whenever necessary.</p>

<p>JavaScript provides three main keywords for declaring variables: let, const, and var.</p>

<h3>let</h3>

<p>Use let when you expect the value of a variable to change.</p>

<pre><code>let age = 20;

age = 21;

console.log(age); // 21</code></pre>

<h3>const</h3>

<p>Use const when you do not intend to reassign a variable.</p>

<pre><code>const country = "Nigeria";

console.log(country);</code></pre>

<p>Attempting to reassign a const variable produces an error.</p>

<h3>var</h3>

<p>var is the older way of declaring variables. Modern JavaScript generally favours let and const because their scoping rules make code easier to manage.</p>

<pre><code>var username = "Justice";

console.log(username);</code></pre>

<p>A useful beginner rule is to use const by default and use let when reassignment is necessary.</p>

<h2>4. JavaScript Data Types</h2>

<p>A data type describes the kind of value stored in a variable. JavaScript has several built-in data types.</p>

<h3>Strings</h3>

<p>A string represents text.</p>

<pre><code>const name = "Justice";
const message = "Welcome to JavaScript";</code></pre>

<h3>Numbers</h3>

<p>Numbers represent numerical values, including integers and decimal values.</p>

<pre><code>const age = 25;
const price = 1500.50;</code></pre>

<h3>Booleans</h3>

<p>A boolean has only two possible values: true or false.</p>

<pre><code>const isLoggedIn = true;
const hasPaid = false;</code></pre>

<h3>Undefined</h3>

<p>undefined usually means a variable has been declared but has not received a value.</p>

<pre><code>let address;

console.log(address); // undefined</code></pre>

<h3>Null</h3>

<p>null represents an intentional absence of a value.</p>

<pre><code>const selectedUser = null;</code></pre>

<h3>Objects</h3>

<p>Objects store related information using key-value pairs.</p>

<pre><code>const user = {
    name: "Justice",
    age: 25,
    country: "Nigeria"
};</code></pre>

<h3>Arrays</h3>

<p>Arrays store ordered collections of values.</p>

<pre><code>const skills = ["HTML", "CSS", "JavaScript"];</code></pre>

<h2>5. Operators in JavaScript</h2>

<p>Operators allow you to perform calculations, compare values, and combine conditions.</p>

<h3>Arithmetic Operators</h3>

<pre><code>const a = 10;
const b = 5;

console.log(a + b); // 15
console.log(a - b); // 5
console.log(a * b); // 50
console.log(a / b); // 2
console.log(a % b); // 0</code></pre>

<p>The remainder operator (%) returns what remains after division.</p>

<h3>Comparison Operators</h3>

<pre><code>console.log(10 > 5);  // true
console.log(10 < 5);  // false
console.log(10 >= 10); // true
console.log(5 === 5); // true
console.log(5 !== 3); // true</code></pre>

<p>The strict equality operator (===) compares values without performing automatic type conversion. It is generally preferred over loose equality (==).</p>

<h3>Logical Operators</h3>

<p>Logical operators help combine multiple conditions.</p>

<pre><code>const age = 22;
const hasID = true;

console.log(age >= 18 && hasID);
console.log(age >= 18 || hasID);
console.log(!hasID);</code></pre>

<p>The AND operator (&&) requires both conditions to be true. The OR operator (||) requires at least one condition to be true. The NOT operator (!) reverses a boolean value.</p>

<h2>6. Conditional Statements</h2>

<p>Conditional statements allow a program to make decisions based on conditions.</p>

<h3>if Statement</h3>

<pre><code>const age = 20;

if (age >= 18) {
    console.log("You are allowed to register.");
}</code></pre>

<h3>if and else</h3>

<pre><code>const age = 16;

if (age >= 18) {
    console.log("Access granted");
} else {
    console.log("Access denied");
}</code></pre>

<h3>if, else if, and else</h3>

<pre><code>const score = 75;

if (score >= 80) {
    console.log("Excellent");
} else if (score >= 60) {
    console.log("Very good");
} else if (score >= 40) {
    console.log("Passed");
} else {
    console.log("Failed");
}</code></pre>

<p>JavaScript checks the conditions from top to bottom and executes the first matching branch.</p>

<h2>7. Loops in JavaScript</h2>

<p>Loops allow you to repeat instructions without writing the same code many times.</p>

<h3>for Loop</h3>

<pre><code>for (let i = 1; i <= 5; i++) {
    console.log(i);
}</code></pre>

<p>The loop starts at 1, continues while i is less than or equal to 5, and increases i after every repetition.</p>

<h3>while Loop</h3>

<pre><code>let count = 1;

while (count <= 5) {
    console.log(count);
    count++;
}</code></pre>

<h3>for...of Loop</h3>

<p>for...of is useful for iterating over values in arrays and other iterable collections.</p>

<pre><code>const languages = ["JavaScript", "Python", "Java"];

for (const language of languages) {
    console.log(language);
}</code></pre>

<h2>8. Functions</h2>

<p>A function is a reusable block of code designed to perform a particular task. Functions help organize programs and prevent unnecessary repetition.</p>

<h3>Creating a Function</h3>

<pre><code>function greet() {
    console.log("Hello, welcome!");
}

greet();</code></pre>

<h3>Parameters and Arguments</h3>

<p>Parameters allow functions to receive information. Arguments are the actual values passed when the function is called.</p>

<pre><code>function greetUser(name) {
    console.log("Welcome " + name);
}

greetUser("Justice");</code></pre>

<h3>Return Values</h3>

<p>The return keyword sends a result back to the code that called the function.</p>

<pre><code>function add(a, b) {
    return a + b;
}

const result = add(10, 5);

console.log(result);</code></pre>

<h3>Arrow Functions</h3>

<p>Arrow functions provide a shorter way to write functions.</p>

<pre><code>const multiply = (a, b) => {
    return a * b;
};

console.log(multiply(4, 5));</code></pre>

<h2>9. Arrays and Objects</h2>

<p>Arrays and objects are essential for organizing application data.</p>

<h3>Arrays</h3>

<pre><code>const products = ["Laptop", "Phone", "Mouse"];

console.log(products[0]);

products.push("Keyboard");

console.log(products);</code></pre>

<p>Common array methods include map(), filter(), find(), forEach(), and reduce().</p>

<pre><code>const prices = [100, 200, 300];

const discounted = prices.map(price => price * 0.9);

console.log(discounted);</code></pre>

<h3>Objects</h3>

<pre><code>const product = {
    name: "Laptop",
    price: 1200,
    available: true
};

console.log(product.name);
console.log(product.price);</code></pre>

<p>Objects can also contain functions, which are called methods.</p>

<h2>10. Understanding the DOM</h2>

<p>The Document Object Model is a programming interface that represents an HTML document as a tree of objects. JavaScript can use the DOM to read and change webpage content, styles, and structure.</p>

<p>Consider this HTML:</p>

<pre><code>&lt;h1 id="heading"&gt;Hello World&lt;/h1&gt;</code></pre>

<p>You can select and update the heading using JavaScript:</p>

<pre><code>const heading = document.querySelector("#heading");

heading.textContent = "Welcome to JavaScript";</code></pre>

<h3>Creating HTML Elements</h3>

<pre><code>const paragraph = document.createElement("p");

paragraph.textContent = "This paragraph was created with JavaScript.";

document.body.appendChild(paragraph);</code></pre>

<p>This allows you to build interfaces dynamically instead of writing every element directly into HTML.</p>

<h2>11. Events and Event Listeners</h2>

<p>An event is an action or occurrence that JavaScript can respond to. Examples include clicking a button, typing into an input, submitting a form, and moving the mouse.</p>

<p>An event listener waits for a particular event and executes a function when that event happens.</p>

<pre><code>const button = document.querySelector("#myButton");

button.addEventListener("click", function() {
    console.log("Button clicked!");
});</code></pre>

<p>You can also use an event listener to update webpage content.</p>

<pre><code>const button = document.querySelector("#myButton");
const heading = document.querySelector("#heading");

button.addEventListener("click", () => {
    heading.textContent = "You clicked the button!";
});</code></pre>

<h2>12. Modern JavaScript and ES6+</h2>

<p>ECMAScript is the standard specification that defines JavaScript. ES6, also known as ECMAScript 2015, introduced many features that made JavaScript development more convenient.</p>

<h3>Template Literals</h3>

<pre><code>const name = "Justice";

const message = `Hello, ${name}!`;

console.log(message);</code></pre>

<h3>Destructuring</h3>

<pre><code>const user = {
    name: "Mary",
    age: 24
};

const { name, age } = user;</code></pre>

<h3>Spread Operator</h3>

<pre><code>const first = [1, 2, 3];
const second = [4, 5, 6];

const combined = [...first, ...second];</code></pre>

<h3>Default Parameters</h3>

<pre><code>function greet(name = "Guest") {
    console.log(`Hello, ${name}`);
}

greet();
greet("Justice");</code></pre>

<h2>13. Asynchronous JavaScript</h2>

<p>JavaScript applications frequently perform operations that take time, such as requesting information from a server, loading files, or waiting for a database response.</p>

<p>Asynchronous programming allows JavaScript to manage these operations without unnecessarily blocking other work.</p>

<h3>Callbacks</h3>

<p>A callback is a function passed into another function so that it can be executed later.</p>

<pre><code>function processUser(name, callback) {
    console.log("Processing " + name);

    callback();
}

processUser("Justice", function() {
    console.log("Processing completed");
});</code></pre>

<h3>Promises</h3>

<p>A Promise represents the eventual result of an asynchronous operation. It can be pending, fulfilled, or rejected.</p>

<pre><code>const request = new Promise((resolve, reject) => {
    const success = true;

    if (success) {
        resolve("Request successful");
    } else {
        reject("Request failed");
    }
});

request
    .then(result => console.log(result))
    .catch(error => console.log(error));</code></pre>

<h3>Async and Await</h3>

<p>async and await provide a cleaner way to work with promises.</p>

<pre><code>async function getData() {
    try {
        const response = await fetch("https://jsonplaceholder.typicode.com/users");

        if (!response.ok) {
            throw new Error("Request failed");
        }

        const data = await response.json();

        console.log(data);
    } catch (error) {
        console.log(error.message);
    }
}

getData();</code></pre>

<h2>14. Working with APIs</h2>

<p>An API allows different software applications to communicate and exchange information. A frontend application might request product information from a backend API and then display the returned data.</p>

<p>The Fetch API provides a built-in way to make HTTP requests in modern browsers.</p>

<pre><code>fetch("https://jsonplaceholder.typicode.com/posts")
    .then(response => response.json())
    .then(posts => {
        console.log(posts);
    })
    .catch(error => {
        console.log("Something went wrong:", error);
    });</code></pre>

<p>In this example, JavaScript requests information from an external endpoint, converts the response into JSON, and displays the returned data.</p>

<p>APIs are an important part of frontend and backend development. You will use them when building applications that communicate with databases, authentication systems, payment services, and other platforms.</p>

<h2>15. Error Handling and Debugging</h2>

<p>Errors are a normal part of programming. Developers use debugging techniques to identify problems and correct them.</p>

<h3>Console Methods</h3>

<pre><code>console.log("General information");
console.warn("This is a warning");
console.error("Something went wrong");</code></pre>

<h3>try and catch</h3>

<pre><code>try {
    const result = JSON.parse("invalid JSON");
    console.log(result);
} catch (error) {
    console.log("An error occurred:", error.message);
}</code></pre>

<p>The try block contains code that might fail, while the catch block handles the error.</p>

<p>You should also learn to use browser developer tools. They allow you to inspect HTML, examine network requests, view console messages, and debug JavaScript using breakpoints.</p>

<h2>16. Practical Projects to Build as a Beginner</h2>

<p>Reading about JavaScript is important, but building projects is how you develop practical programming skills.</p>

<ol>
<li><strong>Counter Application:</strong> Create buttons that increase, decrease, and reset a displayed number.</li>
<li><strong>To-Do List:</strong> Allow users to add, complete, and remove tasks.</li>
<li><strong>Calculator:</strong> Build a calculator that performs basic arithmetic operations.</li>
<li><strong>Digital Clock:</strong> Display the current time and update it automatically.</li>
<li><strong>Weather Application:</strong> Request weather information from an API and display the results.</li>
<li><strong>Quiz Application:</strong> Present questions, collect answers, and calculate a score.</li>
<li><strong>Shopping Cart:</strong> Add products, update quantities, remove items, and calculate totals.</li>
<li><strong>Expense Tracker:</strong> Store transactions and calculate spending.</li>
</ol>

<h2>17. Common Mistakes Beginners Should Avoid</h2>

<ul>
<li>Using variables without understanding the difference between let and const.</li>
<li>Confusing assignment (=) with comparison (===).</li>
<li>Forgetting to close brackets, parentheses, and quotation marks.</li>
<li>Writing incorrect indentation and making code difficult to read.</li>
<li>Calling a function without understanding its parameters and return value.</li>
<li>Trying to manipulate an HTML element before it exists in the document.</li>
<li>Ignoring errors displayed in the browser console.</li>
<li>Copying code without understanding what each instruction does.</li>
<li>Using asynchronous operations without handling possible errors.</li>
</ul>

<h2>18. What Should You Learn After JavaScript Fundamentals?</h2>

<p>Once you understand the fundamentals, you can begin exploring more advanced topics.</p>

<ul>
<li><strong>Advanced JavaScript:</strong> Closures, scope, prototypes, classes, modules, and the event loop.</li>
<li><strong>DOM Development:</strong> Building interactive websites and managing browser events.</li>
<li><strong>Git and GitHub:</strong> Tracking code changes and collaborating with other developers.</li>
<li><strong>React:</strong> Building reusable user interfaces with components.</li>
<li><strong>Node.js:</strong> Using JavaScript to develop server-side applications.</li>
<li><strong>Express.js:</strong> Building backend routes and APIs.</li>
<li><strong>Databases:</strong> Learning how applications store and retrieve persistent information.</li>
</ul>

<h2>Conclusion</h2>

<p>JavaScript is a powerful and versatile programming language that plays an important role in modern software development. It allows developers to create interactive websites, build frontend applications, develop backend services, and communicate with external APIs.</p>

<p>Start by understanding variables, data types, operators, conditions, loops, and functions. Then move into arrays, objects, DOM manipulation, events, and asynchronous programming.</p>

<p>Most importantly, practise what you learn. Build small applications, experiment with different approaches, read error messages, and gradually increase the complexity of your projects.</p>

<p>You do not need to understand everything in one day. Consistent practice and a strong understanding of the fundamentals will give you the foundation needed to become a confident JavaScript developer.</p>
"""

article.save()

print("Article updated successfully:", article.title)
