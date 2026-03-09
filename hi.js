function submitContact(form) {

  // Get values from the submitted form only
 const name =document.querySelectorAll(".name").value
   const email= document.querySelectorAll(".email").value // Matches the {{email}} tag
                    // Matches the {{subject}} tag
    const message= document.querySelectorAll(".message").value

  const templateParams = {
    name: name,
    email: email,
    subject: "New Website Inquiry",
    message: message
  };

  // Send email using EmailJS
  emailjs.send("service_343j0nu", "template_wegtb1c", templateParams)
    .then(function(response) {

      const successMsg = document.querySelector("#querysendsuccess");
      if (successMsg) {
        successMsg.style.display = "block";
      }

      alert("Message Sent! We will get back to you soon.");
      form.reset();

      console.log("SUCCESS!", response.status, response.text);

    })
    .catch(function(error) {

      console.error("FAILED...", error);
      alert("Submission failed. Please try again.");

    });
}