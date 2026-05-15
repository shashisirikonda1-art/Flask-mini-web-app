/**
 * TaskFlow – Flask Mini Web App
 * main.js – Frontend interactivity
 * Author : Your Name | 2026
 */

// ── Auto-dismiss flash messages after 4 seconds ──
document.addEventListener("DOMContentLoaded", function () {

    // Auto-hide flash messages
    const flashMessages = document.querySelectorAll(".flash");
    flashMessages.forEach(function (flash) {
        setTimeout(function () {
            flash.style.opacity    = "0";
            flash.style.transform  = "translateY(-8px)";
            flash.style.transition = "opacity 0.4s ease, transform 0.4s ease";
            setTimeout(function () { flash.remove(); }, 400);
        }, 4000);
    });

    // Animate stat numbers counting up
    const statNumbers = document.querySelectorAll(".stat-number");
    statNumbers.forEach(function (el) {
        const target = parseInt(el.textContent, 10);
        if (isNaN(target) || target === 0) return;

        let current  = 0;
        const step   = Math.max(1, Math.floor(target / 20));
        const timer  = setInterval(function () {
            current += step;
            if (current >= target) {
                el.textContent = target;
                clearInterval(timer);
            } else {
                el.textContent = current;
            }
        }, 40);
    });

    // Add submit loading state to the add-task form
    const addTaskForm = document.getElementById("addTaskForm");
    if (addTaskForm) {
        addTaskForm.addEventListener("submit", function () {
            const submitBtn = document.getElementById("submitBtn");
            if (submitBtn) {
                submitBtn.textContent = "⏳ Adding…";
                submitBtn.disabled   = true;
            }
        });
    }

    // Animate task cards on load
    const taskCards = document.querySelectorAll(".task-card");
    taskCards.forEach(function (card, index) {
        card.style.opacity   = "0";
        card.style.transform = "translateY(12px)";
        card.style.transition = "opacity 0.3s ease, transform 0.3s ease";
        setTimeout(function () {
            card.style.opacity   = "1";
            card.style.transform = "translateY(0)";
        }, 60 * index);
    });
});
