
const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

const starBtns = document.querySelectorAll('.star_btn');

starBtns.forEach(function(button) {
    button.addEventListener('click', async function() {
        const response = await fetch(button.dataset.url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken
            }
        });

        if (response.status === 401) {
            window.location.href = '/accounts/login/';
            return;
        }

        if (!response.ok) {
            return;
        }

        const data = await response.json();

        if (data.starred) {
            button.textContent = '★';
        } else {
            button.textContent = '☆';
        }
    });
});


const interestBtns = document.querySelectorAll('.plus_btn, .minus_btn');

interestBtns.forEach(function(button) {
    button.addEventListener('click', async function() {
        const response = await fetch(button.dataset.url, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken
            },
            body: new URLSearchParams({
                action: button.dataset.action
            })
        });

        if (response.status === 401) {
            window.location.href = '/accounts/login/';
            return;
        }

        if (!response.ok) {
            return;
        }

        const data = await response.json();

        button.closest('.interest')
            .querySelector('.interest_num').textContent = data.interest;
    });
});