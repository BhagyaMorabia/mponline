import os

os.makedirs('html_assignment', exist_ok=True)

files = {
    'q1.html': '''<!DOCTYPE html>
<html>
<head>
<title>Text Formatting Tags</title>
</head>
<body>
<h2 align="center"><font color="red">Text Formatting Tags</font></h2>
<table border="1" cellpadding="6" cellspacing="0" align="center">
<tr>
 <th>HTML Tag</th>
 <th>Output</th>
</tr>
<tr>
 <td>normal text</td>
 <td>hello world</td>
</tr>
<tr>
 <td>Font &amp; its attributes</td>
 <td><font color="blue" size="5">hello world</font></td>
</tr>
<tr>
 <td>&lt;B&gt;</td>
 <td><b>Bold</b></td>
</tr>
<tr>
 <td>&lt;I&gt;</td>
 <td><i>Italic</i></td>
</tr>
<tr>
 <td>&lt;U&gt;</td>
 <td><u>Underline</u></td>
</tr>
<tr>
 <td>&lt;EM&gt;</td>
 <td><em>Emphasis</em></td>
</tr>
<tr>
 <td>&lt;STRONG&gt;</td>
 <td><strong>STRONG</strong></td>
</tr>
<tr>
 <td>&lt;TELETYPE&gt;</td>
 <td><tt>TELETYPE</tt></td>
</tr>
<tr>
 <td>&lt;CITE&gt;</td>
 <td><cite>Citation</cite></td>
</tr>
<tr>
 <td>&lt;STRIKE&gt;</td>
 <td><strike>strike through text</strike></td>
</tr>
<tr>
 <td>&lt;BIG&gt;</td>
 <td><big>text in a big font</big></td>
</tr>
<tr>
 <td>&lt;SMALL&gt;</td>
 <td><small>text in a small font</small></td>
</tr>
<tr>
 <td>&lt;SUB&gt;</td>
 <td>a<sub>b</sub></td>
</tr>
<tr>
 <td>&lt;SUP&gt;</td>
 <td>a<sup>b</sup></td>
</tr>
</table>
</body>
</html>''',
    'q2.html': '''<!DOCTYPE html>
<html>
<head>
<title>Specification Table</title>
</head>
<body>
<h3 align="center">Specification Table with Hours and Marks</h3>
<table border="1" cellpadding="6" cellspacing="0" align="center">
<tr>
 <th rowspan="2">Unit No.</th>
 <th rowspan="2">Unit Title</th>
 <th rowspan="2">Teaching Hours</th>
 <th colspan="4">Distribution of Theory Marks</th>
</tr>
<tr>
 <th>R Level</th>
 <th>U Level</th>
 <th>A Level</th>
 <th>Total Marks</th>
</tr>
<tr>
 <td>I</td>
 <td>Introduction to Internet Technology</td>
 <td>2</td><td>4</td><td>4</td><td>0</td><td>8</td>
</tr>
<tr>
 <td>II</td>
 <td>Basics of HTML &amp; CSS</td>
 <td>6</td><td>0</td><td>2</td><td>6</td><td>8</td>
</tr>
<tr>
 <td>III</td>
 <td>Active Server Pages 3.0</td>
 <td>6</td><td>4</td><td>8</td><td>0</td><td>12</td>
</tr>
<tr>
 <td>IV</td>
 <td>Server Side Coding with VBScript and XML</td>
 <td>8</td><td>2</td><td>4</td><td>8</td><td>14</td>
</tr>
<tr>
 <td>V</td>
 <td>ASP Objects &amp; Components</td>
 <td>10</td><td>4</td><td>4</td><td>6</td><td>14</td>
</tr>
<tr>
 <td>VI</td>
 <td>Accessing database with ASP &amp; ADO</td>
 <td>10</td><td>4</td><td>4</td><td>6</td><td>14</td>
</tr>
<tr>
 <td>Total</td>
 <td></td>
 <td>42</td><td>18</td><td>26</td><td>26</td><td>70</td>
</tr>
</table>
</body>
</html>''',
    'q3.html': '''<!DOCTYPE html>
<html>
<head>
<title>HTML List</title>
</head>
<body>
<h3>HTML List: Ordered, Unordered &amp; Definition List</h3>
<hr>
<p>Following is the list of proposed student activities like:</p>
<ol>
 <li>Develop programs related with unit vice topics in computer
 laboratory.</li>
 <li>Develop any module of to be useful in real life application.</li>
 <li>Multimedia presentation of module developed by students.</li>
</ol>
<hr>
<p>List of Software/Learning Websites</p>
<ul>
 <li><a href="https://www.w3schools.com/asp">ASP Tutorial - W3Schools</a></li>
 <li><a href="https://www.webwiz.co.uk">Classic ASP Tutorials &amp;
 Articles - Web Wiz</a></li>
 <li><a href="https://www.w3schools.com/html">HTML Tutorial - W3Schools</a></li>
 <li><a href="https://www.csstutorial.net">CSS Tutorial</a></li>
 <li><a href="https://www.tutorialspoint.com/vbscript/index.htm">VBScript
 Tutorial - Tutorials Point</a></li>
 <li><a href="https://www.w3schools.com/ADO/default.asp">ADO Tutorial -
 W3Schools</a></li>
</ul>
<hr>
<dl>
 <dt>HTML</dt>
 <dd>Hyper Text Markup Language</dd>
 <dt>XML</dt>
 <dd>eXtensible Markup Language</dd>
</dl>
</body>
</html>''',
    'q4.html': '''<!DOCTYPE html>
<html>
<head>
<title>Employee Registration Form</title>
</head>
<body>
<h1 align="center"><font color="red">Employee Registration Form</font></h1>
<form action="#" method="post">
<p>
<input type="radio" name="title" checked> Mr.
<input type="radio" name="title"> Mrs.
<input type="radio" name="title"> Ms.
</p>
<table>
<tr><td>First Name</td>
 <td><input type="text" placeholder="First Name"></td></tr>
<tr><td>Last Name</td>
 <td><input type="text" placeholder="Last Name"></td></tr>
<tr><td>Mail Address1</td><td><input type="text"></td></tr>
<tr><td>Mail Address2</td><td><input type="text"></td></tr>
<tr><td>City</td><td><input type="text"></td></tr>
<tr><td>State</td>
 <td>
 <select>
 <option>Gujarat</option>
 <option>Maharashtra</option>
 <option>Rajasthan</option>
 </select>
 </td></tr>
<tr><td>Zip</td><td><input type="text"></td></tr>
<tr><td>Upload Photo</td><td><input type="file"></td></tr>
<tr><td>E-Mail</td><td><input type="email"></td></tr>
<tr><td>Mobile</td><td><input type="text" value="+91"></td></tr>
<tr><td>Languages known</td>
 <td>
 <input type="checkbox" checked> Gujarati<br>
 <input type="checkbox" checked> Hindi<br>
 <input type="checkbox" checked> English<br>
 <input type="checkbox"> Marathi
 </td></tr>
<tr><td>Additional Information</td>
 <td><textarea placeholder="Optional"></textarea></td></tr>
</table>
<br>
<input type="submit" value="submit">
<input type="reset" value="reset">
</form>
</body>
</html>''',
    'q5.html': '''<!DOCTYPE html>
<html>
<head>
<title>My First Web Page</title>
</head>
<body bgcolor="lightyellow" text="darkblue">
<font face="Arial" size="6" color="darkblue">
 <h1>My First Web Page</h1>
</font>
<font face="Verdana" size="4" color="green">
This is my first web page, created using the font tag with its
face, size and color attributes.
</font>
</body>
</html>''',
    'q6.html': '''<!DOCTYPE html>
<html>
<head>
<title>My Details</title>
</head>
<body>
<p align="left">Name: ABC XYZ</p>
<p align="center">Age: 20</p>
<p align="right">Address: Sample City, Sample State</p>
<p align="left">Phone: 9999999999</p>
<p align="center">Register Number: 12345</p>
<p align="right">Class: XII</p>
</body>
</html>''',
    'q7.html': '''<!DOCTYPE html>
<html>
<head>
<title>About HTML</title>
</head>
<body>
<h2>About HTML</h2>
<p>
HTML stands for Hyper Text Markup Language. It is the standard
markup language used to create web pages. HTML describes the
structure of a web page using a series of elements and tags.
</p>
</body>
</html>''',
    'q8.html': '''<!DOCTYPE html>
<html>
<head>
<title>Centered Image</title>
</head>
<body>
<div align="center">
<img src="sample.jpg" alt="Sample Image" width="300" height="200">
</div>
</body>
</html>''',
    'q9.html': '''<!DOCTYPE html>
<html>
<head>
<title>Image Link</title>
</head>
<body>
<a href="page2.html">
<img src="sample.jpg" alt="Sample Image" width="200" height="150" align="left">
</a>
</body>
</html>''',
    'page2.html': '''<!DOCTYPE html>
<html>
<head>
<title>Page 2</title>
</head>
<body>
<h2>This is Page 2</h2>
<p>You navigated here from Q9.</p>
</body>
</html>''',
    'q10.html': '''<!DOCTYPE html>
<html>
<head>
<title>External Links</title>
</head>
<body>
<a href="https://www.google.com" target="_blank" title="Visit Google">
Google</a><br>
<a href="https://www.wikipedia.org" target="_blank" title="Visit Wikipedia">
Wikipedia</a><br>
<a href="https://www.w3schools.com" target="_blank" rel="noopener"
 title="Visit W3Schools">W3Schools</a>
</body>
</html>''',
    'q11.html': '''<!DOCTYPE html>
<html>
<head>
<title>Moving Message</title>
</head>
<body bgcolor="pink">
<marquee behavior="scroll" direction="left">
 <font color="red" size="6">Welcome to my Web Page!</font>
</marquee>
</body>
</html>''',
    'q12.html': '''<!DOCTYPE html>
<html>
<head>
<title>Second Semester Courses</title>
</head>
<body>
<h3>Second Semester Subjects</h3>
<ol>
 <li>Mathematics II</li>
 <li>Data Structures</li>
 <li>Digital Electronics</li>
 <li>Object Oriented Programming</li>
 <li>Communication Skills</li>
</ol>
</body>
</html>''',
    'q13.html': '''<!DOCTYPE html>
<html>
<head>
<title>Diploma Programmes</title>
</head>
<body>
<h3>Diploma Programmes Offered</h3>
<ul>
 <li>Computer Engineering</li>
 <li>Information Technology</li>
 <li>Electronics &amp; Communication Engineering</li>
 <li>Mechanical Engineering</li>
 <li>Civil Engineering</li>
</ul>
</body>
</html>''',
    'q14.html': '''<!DOCTYPE html>
<html>
<head>
<title>Student Table</title>
</head>
<body>
<table border="1" cellpadding="6" cellspacing="0">
<tr>
 <th>Reg. Number</th>
 <th>Student Name</th>
 <th>Year/Semester</th>
 <th>Date of Admission</th>
</tr>
<tr>
 <td>1001</td>
 <td>Rahul Sharma</td>
 <td>1st Year / Sem 1</td>
 <td>01-07-2024</td>
</tr>
<tr>
 <td>1002</td>
 <td>Priya Mehta</td>
 <td>1st Year / Sem 1</td>
 <td>02-07-2024</td>
</tr>
</table>
</body>
</html>''',
    'q15_index.html': '''<!DOCTYPE html>
<html>
<head>
<title>Audio Video Frames</title>
</head>
<frameset cols="50%,50%">
 <frame src="q15_audio.html" name="frame1">
 <frame src="q15_video.html" name="frame2">
</frameset>
</html>''',
    'q15_audio.html': '''<!DOCTYPE html>
<html>
<body>
<audio controls>
 <source src="song.mp3" type="audio/mpeg">
 Your browser does not support the audio tag.
</audio>
</body>
</html>''',
    'q15_video.html': '''<!DOCTYPE html>
<html>
<body>
<video width="320" height="240" controls>
 <source src="movie.mp4" type="video/mp4">
 Your browser does not support the video tag.
</video>
</body>
</html>''',
    'q16_index.html': '''<!DOCTYPE html>
<html>
<head>
<title>Three Frames Layout</title>
</head>
<frameset cols="20%,60%,20%">
 <frame src="q16_contents.html" name="contents">
 <frame src="q16_body.html" name="body">
 <frame src="q16_remarks.html" name="remarks">
</frameset>
</html>''',
    'q16_contents.html': '''<!DOCTYPE html>
<html>
<body>
<h4>Contents</h4>
</body>
</html>''',
    'q16_body.html': '''<!DOCTYPE html>
<html>
<body>
<h4>Body of Page</h4>
</body>
</html>''',
    'q16_remarks.html': '''<!DOCTYPE html>
<html>
<body>
<h4>Remarks</h4>
</body>
</html>''',
    'q17_index.html': '''<!DOCTYPE html>
<html>
<head>
<title>Three Frames Layout</title>
</head>
<frameset cols="20%,60%,20%">
 <frame src="q16_contents.html" name="contents">
 <frame src="q16_body.html" name="body">
 <frame src="q16_remarks.html" name="remarks">
</frameset>
</html>''',
    'q18.html': '''<!DOCTYPE html>
<html>
<head>
<title>Bio-Data</title>
</head>
<body>
<h2 align="center">BIO-DATA</h2>
<table border="1" cellpadding="8" cellspacing="0" align="center">
<tr><td>Name</td><td>ABC XYZ</td></tr>
<tr><td>Father's Name</td><td>XYZ ABC</td></tr>
<tr><td>Date of Birth</td><td>01-01-2000</td></tr>
<tr><td>Gender</td><td>Male</td></tr>
<tr><td>Address</td><td>123, Sample Street, City</td></tr>
<tr><td>Qualification</td><td>Diploma in Computer Engineering</td></tr>
<tr><td>Email</td><td>abc@example.com</td></tr>
<tr><td>Phone</td><td>9999999999</td></tr>
</table>
</body>
</html>''',
    'q19.html': '''<!DOCTYPE html>
<html>
<head>
<title>HTML Character Entities</title>
</head>
<body>
<h3>Common HTML Character Elements (Entities)</h3>
<table border="1" cellpadding="6" cellspacing="0">
<tr>
 <th>Entity Code</th>
 <th>Rendered Result</th>
 <th>Description</th>
</tr>
<tr><td>&amp;lt;</td><td>&lt;</td><td>Less than</td></tr>
<tr><td>&amp;gt;</td><td>&gt;</td><td>Greater than</td></tr>
<tr><td>&amp;amp;</td><td>&amp;</td><td>Ampersand</td></tr>
<tr><td>&amp;quot;</td><td>&quot;</td><td>Double quotation mark</td></tr>
<tr><td>&amp;copy;</td><td>&copy;</td><td>Copyright sign</td></tr>
<tr><td>&amp;reg;</td><td>&reg;</td><td>Registered trademark</td></tr>
<tr><td>&amp;cent;</td><td>&cent;</td><td>Cent sign</td></tr>
<tr><td>&amp;pound;</td><td>&pound;</td><td>Pound sign</td></tr>
<tr><td>&amp;nbsp;</td><td>(space)</td><td>Non-breaking space</td></tr>
</table>
</body>
</html>''',
    'q20_index.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Home</title></head>
<body>
<h1>Online BookStore</h1>
<nav>
<a href="q20_index.html">Home</a> |
<a href="q20_register.html">Register</a> |
<a href="q20_login.html">Login</a> |
<a href="q20_catalog.html">Books</a> |
<a href="q20_cart.html">Cart</a>
</nav>
<hr>
<h2>Welcome to BookStore</h2>
<p>Browse thousands of books at the best prices.</p>
</body>
</html>''',
    'q20_register.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Register</title></head>
<body>
<h1>Create an Account</h1>
<form action="q20_login.html" method="post">
Full Name: <input type="text" name="name"><br><br>
Email: <input type="email" name="email"><br><br>
Password: <input type="password" name="password"><br><br>
<input type="submit" value="Register">
</form>
<a href="q20_index.html">Back to Home</a>
</body>
</html>''',
    'q20_login.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Login</title></head>
<body>
<h1>User Login</h1>
<form action="q20_profile.html" method="post">
Email: <input type="email" name="email"><br><br>
Password: <input type="password" name="password"><br><br>
<input type="submit" value="Login">
</form>
<a href="q20_index.html">Back to Home</a>
</body>
</html>''',
    'q20_profile.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - My Profile</title></head>
<body>
<h1>User Profile</h1>
<p>Name: ABC XYZ</p>
<p>Email: abc@example.com</p>
<a href="q20_catalog.html">Continue Shopping</a> |
<a href="q20_index.html">Home</a>
</body>
</html>''',
    'q20_catalog.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Catalog</title></head>
<body>
<h1>Books Catalog</h1>
<table border="1" cellpadding="6" cellspacing="0">
<tr><th>Book</th><th>Author</th><th>Price</th><th></th></tr>
<tr>
 <td>The Alchemist</td><td>Paulo Coelho</td><td>Rs. 299</td>
 <td><a href="q20_cart.html">Add to Cart</a></td>
</tr>
<tr>
 <td>Atomic Habits</td><td>James Clear</td><td>Rs. 399</td>
 <td><a href="q20_cart.html">Add to Cart</a></td>
</tr>
</table>
<a href="q20_index.html">Home</a>
</body>
</html>''',
    'q20_cart.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Shopping Cart</title></head>
<body>
<h1>Shopping Cart</h1>
<table border="1" cellpadding="6" cellspacing="0">
<tr><th>Book</th><th>Quantity</th><th>Price</th></tr>
<tr><td>The Alchemist</td><td>1</td><td>Rs. 299</td></tr>
</table>
<p>Total: Rs. 299</p>
<a href="q20_payment.html">Proceed to Payment</a>
</body>
</html>''',
    'q20_payment.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Payment</title></head>
<body>
<h1>Payment by Credit Card</h1>
<form action="q20_confirmation.html" method="post">
Card Number: <input type="text" name="cardnumber"><br><br>
Name on Card: <input type="text" name="cardname"><br><br>
Expiry Date: <input type="month" name="expiry"><br><br>
CVV: <input type="password" name="cvv"><br><br>
<input type="submit" value="Pay Now">
</form>
</body>
</html>''',
    'q20_confirmation.html': '''<!DOCTYPE html>
<html>
<head><title>BookStore - Order Confirmation</title></head>
<body>
<h1>Order Confirmed</h1>
<p>Thank you for your purchase. Your order has been placed
successfully.</p>
<a href="q20_index.html">Back to Home</a>
</body>
</html>''',
    'q21_home.html': '''<!DOCTYPE html>
<html>
<head>
<title>ABC XYZ - Home</title>
</head>
<body>
<h1>ABC XYZ</h1>
<hr>
<p>
Hi, I am <strong>ABC XYZ</strong>, a student with ID
<strong>12345</strong>. I enjoy learning web development and
exploring new technologies.
</p>
<img src="profile.jpg" alt="My Photo" width="200" height="200">
<p><a href="q21_favorites.html">Visit my favorite websites</a></p>
</body>
</html>''',
    'q21_favorites.html': '''<!DOCTYPE html>
<html>
<head>
<title>My Favorite Websites</title>
</head>
<body>
<h1>My Favorite Websites</h1>
<ul>
 <li><a href="https://www.w3schools.com">W3Schools</a></li>
 <li>
 <a href="https://www.wikipedia.org">
 <img src="wikipedia.jpg" alt="Wikipedia" width="100" height="60">
 </a>
 </li>
</ul>
<p><a href="q21_home.html">Back to Home</a></p>
</body>
</html>''',
    'q22_chocolate.html': '''<!DOCTYPE html>
<html>
<head>
<title>Types of Chocolate</title>
<meta name="description" content="A comparison of different types
 of chocolate and their cocoa content.">
</head>
<body>
<h1>ABC XYZ - ID: 12345</h1>
<table border="5" cellpadding="6" cellspacing="0">
<tr>
 <th>Type of chocolate</th><th>Color</th><th>Image</th>
 <th>Percentage of cocoa solids</th>
</tr>
<tr>
 <td rowspan="2">Non White</td>
 <td>dark</td>
 <td><img src="dark.jpg" width="100" height="100" alt="Dark Chocolate"></td>
 <td>74.4%</td>
</tr>
<tr>
 <td>milk</td>
 <td><img src="milk.jpg" width="100" height="100" alt="Milk Chocolate"></td>
 <td>40.0%</td>
</tr>
<tr>
 <td>White</td>
 <td>white</td>
 <td><img src="white.jpg" width="100" height="100" alt="White Chocolate"></td>
 <td>27.4%</td>
</tr>
<tr>
 <td colspan="3">Conclusion</td>
 <td>The non white chocolate has more cocoa solids</td>
</tr>
</table>
<h2><a href="q22_health.html">Is chocolate healthy?</a></h2>
</body>
</html>''',
    'q22_health.html': '''<!DOCTYPE html>
<html>
<head>
<title>Chocolate Health Effects</title>
</head>
<body>
<h1>Chocolate Health Effects</h1>
<ul>
 <li>Positive
 <ol>
 <li>Cocoa or dark chocolate may positively affect the
 circulatory system</li>
 <li>Chocolate may boost cognitive abilities</li>
 <li>Dark chocolate may lower cholesterol levels in adults</li>
 <li>Chocolate consumption correlates with lower Body Mass
 Index</li>
 <li>Other possible effects under basic research include
 anticancer, brain stimulator, cough preventor and
 antidiarrhoeal activities</li>
 </ol>
 </li>
 <li>Negative
 <ol>
 <li>Chocolate is believed to cause heartburn</li>
 <li>The unconstrained consumption of large quantities of any
 energy-rich food, such as chocolate, without a
 corresponding increase in activity, is thought to
 increase the risk of obesity</li>
 <li>Raw chocolate is high in cocoa butter, a fat which is
 removed during chocolate refining, then added back in
 varying proportions during the manufacturing process.
 Manufacturers may add other fats, sugars, and milk as
 well, all of which increase the caloric content of
 chocolate</li>
 <li>Chocolate and cocoa contain moderate to high amounts of
 oxalate, which can cause some health concerns
 particularly for individuals at risk for kidney stones</li>
 <li>Chocolate absorbs lead from the environment during
 production, and there is a slight concern of mild lead
 poisoning for some types of chocolate</li>
 </ol>
 </li>
</ul>
<h3><a href="q22_chocolate.html">Back to Types of Chocolate</a></h3>
</body>
</html>''',
    'q23.html': '''<!DOCTYPE html>
<html>
<head>
<title>ISC Questionnaire</title>
</head>
<body>
<h1>ISC Questionare</h1>
<form action="#" method="post">
<p>Student Name: <input type="text" name="sname"></p>
<p>Password: <input type="password" name="pwd"></p>
<p>Prefered Courses:<br>
<input type="checkbox" name="course" value="Networks"> Networks
<input type="checkbox" name="course" value="Web Programming"> Web Programming
<input type="checkbox" name="course" value="Data Structures"> Data Structures
<input type="checkbox" name="course" value="OS"> OS
</p>
<p>How many hours you study every day?<br>
<input type="radio" name="hours" value="1-3"> 1-3 hours
<input type="radio" name="hours" value="4-5"> 4-5 hours
<input type="radio" name="hours" value="6+"> more than 6 hours
</p>
<p>Rate ISC Deprtment:
<select name="rating">
 <option>Excellent</option>
 <option>Good</option>
 <option>Average</option>
 <option>Poor</option>
</select>
</p>
<p>Further Comments:<br>
<textarea rows="5" cols="40"></textarea>
</p>
<input type="reset" value="Reset">
<input type="submit" value="Submit Form">
</form>
</body>
</html>''',
    'q24.html': '''<!DOCTYPE html>
<html>
<head>
<title>New User Registration Form</title>
</head>
<body>
<h1>New User Registration Form</h1>
<form action="#" method="post">
<p>Username: <input type="text" name="username"></p>
<p>E-mail Address:
<input type="email" name="email" placeholder="name@domain.com"></p>
<p>Date of Birth: <input type="date" name="dob"> (yyyy-mm-dd)</p>
<p>HTML Experience Years: 0
<input type="range" name="experience" min="0" max="100" value="0">
100 years.</p>
<p>Number of Children:
<input type="number" name="children" min="0" value="0"></p>
<p>Personal Page URL:
<input type="url" name="url" placeholder="HTTP://domain.com"></p>
<p>Registration renewal month:
<input type="month" name="renewal"></p>
<input type="submit" value="Submit">
<input type="reset" value="Clear">
</form>
</body>
</html>'''
}

# Generate dummy image and media files
dummy_files = [
    'sample.jpg', 'dark.jpg', 'milk.jpg', 'white.jpg', 
    'profile.jpg', 'wikipedia.jpg', 'song.mp3', 'movie.mp4'
]

for dummy in dummy_files:
    # Creating small 1-byte dummy files so the browser doesn't block loading forever,
    # though images will be broken links visually which is fine.
    with open(f"html_assignment/{dummy}", "w") as f:
        f.write(" ")

for filename, content in files.items():
    with open(f"html_assignment/{filename}", "w", encoding="utf-8") as f:
        f.write(content)

# Generate an index.html file to easily open all questions
index_content = """<!DOCTYPE html>
<html>
<head><title>HTML Assignment Index</title>
<style>
    body { font-family: Arial, sans-serif; margin: 40px; }
    h1 { color: #333; }
    ul { list-style-type: none; padding: 0; }
    li { margin: 10px 0; }
    a { text-decoration: none; color: #0066cc; font-size: 18px; }
    a:hover { text-decoration: underline; }
</style>
</head>
<body>
    <h1>HTML Assignment Codes</h1>
    <p>Click on the links below to open each question's output and take a screenshot.</p>
    <ul>
"""
for idx in range(1, 25):
    # Some questions have special files
    if idx == 15:
        link = "q15_index.html"
    elif idx == 16:
        link = "q16_index.html"
    elif idx == 17:
        link = "q17_index.html"
    elif idx == 20:
        link = "q20_index.html"
    elif idx == 21:
        link = "q21_home.html"
    elif idx == 22:
        link = "q22_chocolate.html"
    else:
        link = f"q{idx}.html"
    
    index_content += f'        <li><a href="{link}" target="_blank">Question {idx}</a></li>\\n'
    
index_content += """    </ul>
</body>
</html>"""

with open("html_assignment/index.html", "w", encoding="utf-8") as f:
    f.write(index_content)

print("Files created successfully.")
