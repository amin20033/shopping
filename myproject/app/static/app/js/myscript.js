$("#slider1, #slider2, #slider3").owlCarousel({
  loop: true,
  margin: 20,
  responsiveClass: true,
  responsive: {
    0: {
      items: 1,
      nav: false,
      autoplay: true,
    },
    600: {
      items: 3,
      nav: true,
      autoplay: true,
    },
    1000: {
      items: 5,
      nav: true,
      loop: true,
      autoplay: true,
    },
  },
});
$("#RegistrationBtn").click(function (e) {
  e.preventDefault();
  let name = $("#name").val();
  let email = $("#email").val();
  let password = $("#password").val();
  let confirmpassword = $("#confirmpassword").val();
  let csrfmiddlewaretoken = $("input[name='csrfmiddlewaretoken']").val();
  console.log(name, email, password, confirmpassword, csrfmiddlewaretoken)
  if(name=="" || email=="" || password=="" || confirmpassword==""){
    $("#msg").html(`<div class="alert alert-danger mt-3">
          All the fields are required
        </div>`);
        $("#msg").addClass("alert alert-danger text-center p-3 m-3");
  } else{
  $.ajax({
    url: "/registration/",
    method: "POST",
    data: {
      name: name,
      email: email,
      password: password,
      confirmpassword: confirmpassword,
      csrfmiddlewaretoken: csrfmiddlewaretoken,
    },
    success: function (response) {
      if (response.status == "success") {
        $("#msg").removeClass("alert alert-danger text-center p-3 m-3");
        $("#msg").addClass("alert alert-success text-center p-3 m-3");
        $("#msg").html(`<div class="alert alert-success mt-3">
          <strong>User Registration successful!</strong><br>
          You will be redirected to the login page shortly.<br>
          If you are not redirected,
          <a href="/login/" class="alert-link">click here</a> to go to the Login page.
        </div>`);
        setTimeout(() => {
          window.location.href = "/login/";
        }, 3500);
      } else if (
        response.message==`Username already exists!! Please login now...`
      ) {
        $("#msg").html(`<div class="alert alert-danger mt-3">
          <strong>Username already exists!! Please login now...</strong><br>
          You will be redirected to the login page shortly.<br>
          If you are not redirected,
          <a href="/login/" class="alert-link">click here</a> to go to the Login page.
        </div>`);
        $("#msg").addClass("alert alert-danger text-center p-3 m-3");
        $("#formRegister")[0].reset();
        setTimeout(() => {
          $("#msg").html("");
          $("#msg").removeClass("alert alert-danger text-center p-3 m-3");
          window.location.href = "/login/";
        }, 3500);
      } else {
        $("#msg").addClass("alert alert-danger text-center p-3 m-3");
        $("#msg").html(`${response.message}`);
        $("#inputPassword2").val("");
        $("#inputPassword1").val("");
        setTimeout(() => {
          $("#msg").html("");
          $("#msg").removeClass("alert alert-danger text-center p-3 m-3");
        }, 3500);
      }
    },
    error: function (err) {
      $("#msg").html(`${err}`);
      $("#msg").addClass("alert alert-danger text-center p-3 m-3");
      $("#formRegister")[0].reset();
      setTimeout(() => {
        $("#msg").html("");
        $("#msg").removeClass("alert alert-danger text-center p-3 m-3");
      }, 3500);
    },
  
  })};
});
$("#loginBtn").click(function (e) {
  e.preventDefault();
  console.log("Ajax");
  let username = $("#exampleInputEmail1").val();
  let loginpassword = $("#exampleInputPassword1").val();
  let csrfmiddlewaretoken = $("input[name='csrfmiddlewaretoken']").val();
  console.log(username, loginpassword, csrfmiddlewaretoken);
  $.ajax({
    url: "/login/",
    method: "POST",
    data: {
      username: username,
      loginpassword: loginpassword,
      csrfmiddlewaretoken: csrfmiddlewaretoken,
    },
    success: function (response) {
      if (response.status == "success") {
        $("#msg").removeClass("alert alert-danger m-3 p-3");
        $("#msg").addClass("alert alert-success m-3 p-3");
        $("#msg").html(`
        <div class="alert alert-success mt-3">
          <strong>Login successful!</strong><br>
          You will be redirected to the home page shortly.<br>
          If you are not redirected,
          <a href="/" class="alert-link">click here</a> to go to the home page.
        </div>
      `);
        setTimeout(() => {
          window.location.href = "/";
        }, 3500);
      } else {
        if (response.message == "Please Register, username do not exist") {
          $("#msg").html(`${response.message}`);
          $("#msg").addClass("alert alert-danger m-3 p-3");
          setTimeout(() => {
            $("#msg").removeClass("alert alert-danger m-3 p-3");
            window.location.href = "/registration/";
          }, 3500);
        } else {
          $("#msg").html(`${response.message}`);
          $("#msg").addClass("alert alert-danger m-3 p-3");
          setTimeout(() => {
            $("#msg").html("");
            $("#msg").removeClass("alert alert-danger text-center p-3 m-3");
          }, 3500);
        }
      }
    },
    error: function (err) {
      $("#msg").html(`${err}`);
      setTimeout(() => {
        $("#msg").html("");
        $("#msg").removeClass("alert alert-danger text-center p-3 m-3");
      }, 3500);
      $("#msg").addClass("alert alert-danger m-3 p-3");
    },
  });
});
$("input").addClass("form-control mt-2");
$("li").css("color", "red");
$("li").css("list-style", "none");
$("ul.myL li").css("color", "black");
