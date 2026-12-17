const addExpenseButton = document.getElementById("toggle-expense");
const expenseForm = document.getElementById("add-expense");

addExpenseButton.addEventListener("click", function () {
  expenseForm.classList.toggle("hidden");
});

// Get category data from Flask
const chartDataElement = document.getElementById("chart-data");
const categoryTotals = JSON.parse(chartDataElement.textContent);

// Prepare labels and values
const labels = Object.keys(categoryTotals);
const values = Object.values(categoryTotals);

// Create expense chart
const chartCanvas = document.getElementById("expenseChart");

new Chart(chartCanvas, {
  type: "doughnut",

  data: {
    labels: labels,

    datasets: [
      {
        data: values,
        backgroundColor: [
          "#8b5cf6",
          "#06b6d4",
          "#f59e0b",
          "#ec4899",
          "#10b981",
          "#6366f1",
        ],
        borderWidth: 0,
      },
    ],
  },

  options: {
    responsive: true,
    maintainAspectRatio: false,

    plugins: {
      legend: {
        position: "bottom",
        labels: {
          color: "#ffffff",
          padding: 20,
        },
      },
    },
  },
});

// Get category summary container
const categorySummaryList = document.getElementById("category-summary-list");

// Calculate total spending
const totalSpending = Object.values(categoryTotals).reduce(
  (total, amount) => total + amount,
  0,
);

// Create category summary
Object.entries(categoryTotals).forEach(([category, amount]) => {
  // Calculate percentage
  const percentage = totalSpending > 0 ? (amount / totalSpending) * 100 : 0;

  // Create HTML elements
  const categoryItem = document.createElement("div");
  categoryItem.className = "category-summary-item";
  const categoryColors = [
    "#8b5cf6",
    "#06b6d4",
    "#f59e0b",
    "#ec4899",
    "#10b981",
    "#6366f1",
  ];

  const categoryIndex = Object.keys(categoryTotals).indexOf(category);
  const categoryColor = categoryColors[categoryIndex % categoryColors.length];
  categoryItem.innerHTML = `
        <div class="category-summary-info">
            <span>${category}</span>
            <span>${amount.toFixed(2)} ₺ · ${percentage.toFixed(1)}%</span>
        </div>

        <div class="category-progress">
            <div
                class="category-progress-fill"
                style="width: ${percentage}%; background-color: ${categoryColor}">
            ></div>
        </div>
    `;

  categorySummaryList.appendChild(categoryItem);
});
