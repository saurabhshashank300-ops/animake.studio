function submitContact(form) {
  // 1. Prepare the parameters
  // Ensure these keys (name, email, subject, message) 
  // are exactly what you use inside {{ }} in EmailJS
  const templateParams = {
    name: document.querySelector("#name").value,
    email: document.querySelector("#email").value, // Matches the {{email}} tag
    subject: "New Website Inquiry",                // Matches the {{subject}} tag
    message: document.querySelector("#message").value // Matches the {{message}} tag
  };

  // 2. Send using your IDs
  emailjs.send("service_343j0nu", "template_wegtb1c", templateParams)
    .then(function(response) {
      document.querySelector("#querysendsuccess").style.display = "block";
      alert("Message Sent! We will get back to you soon.");
      form.reset();
      console.log("SUCCESS!", response.status, response.text);
    })
    .catch(function(error) {
      console.error("FAILED...", error);
      alert("Submission failed. Error: " + JSON.stringify(error));
    });
}