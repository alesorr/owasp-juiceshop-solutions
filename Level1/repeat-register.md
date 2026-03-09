## Repetitive Registration
### Challange: Follow the DRY principle while registering a user.

To fullfil this task you need to open up a new registration form, choose a password (es. 12345), then fulfill the 'RepeatedPassword' with the same password '12345' and if you try using a different password an alert will shows up (password mismatch). 

The vulnerability is found in the way the form manage the password used, in fact after you repeat the same password, in cas you change the original password nothing happen and you will be able to register the user, despite the password mismatch

