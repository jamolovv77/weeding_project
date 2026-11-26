
document.addEventListener('DOMContentLoaded', function () {

    // Кушодани лифофаҳо
    document.querySelectorAll('.envelope').forEach(function (button) {

        button.addEventListener('click', function () {

            const output = document.getElementById('envelope-message');

            if (output) {
                output.textContent = button.dataset.message;
            }

            document.querySelectorAll('.envelope').forEach(function (item) {
                item.classList.remove('selected');
            });

            button.classList.add('selected');

        });

    });


    // Ҳисобкунаки баръакси рӯзи тӯй
    const countdown = document.querySelector('.countdown');

    if (countdown) {

        const target = new Date(countdown.dataset.date).getTime();

        function updateCountdown() {

            const distance = target - Date.now();

            if (Number.isNaN(target)) return;

            const values = {
                days: Math.max(0, Math.floor(distance / 86400000)),
                hours: Math.max(0, Math.floor((distance % 86400000) / 3600000)),
                minutes: Math.max(0, Math.floor((distance % 3600000) / 60000)),
                seconds: Math.max(0, Math.floor((distance % 60000) / 1000))
            };

            Object.keys(values).forEach(function (id) {

                const element = document.getElementById(id);

                if (element) {
                    element.textContent = values[id];
                }

            });

        }

        updateCountdown();

        setInterval(updateCountdown, 1000);

    }

});
