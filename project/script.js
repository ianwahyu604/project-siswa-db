const button = document.querySelector(".btn");

button.addEventListener("click", function () {
  alert("Selamat datang!");
});

const changeColorButton = document.querySelector("#changeColor");
const statusText = document.querySelector("#statusText");

let count = 0;

changeColorButton.addEventListener("click", function () {
  document.body.classList.toggle("blue-theme");

  count++;
  statusText.textContent = "Tema diganti " + count + " kali";
});
