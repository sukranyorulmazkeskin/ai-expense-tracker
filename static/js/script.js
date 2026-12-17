const addExpenseButton = document.getElementById("toggle-expense");
const expenseForm = document.getElementById("add-expense");

addExpenseButton.addEventListener("click", function () {
  expenseForm.classList.toggle("hidden");
});
