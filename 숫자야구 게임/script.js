resetInput();
resetResult();

function generateNum() {
    let i = 0;
    let num = [];
    for (i; i < 3; i++) {
        num[i] = Math.floor((Math.random() * 10));
        for (let j = 0; j < i; j++) {
            if (num[i] == num[j]) {
                i--
            }
        }
    }

    return num;
}
let num = generateNum();


let leftAttempts = 9;
let attempts = document.getElementById("attempts");
attempts.textContent = leftAttempts;

function resetInput() {
    const input = document.querySelectorAll(".input-field");

    for (let i = 0; i < input.length; i++) {
        input[i].value = "";
    }
}

function resetResult() {
    const result = document.querySelector("#results");
    result.textContent = "";
}






function check_numbers() {
    let user_num = [];
    user_num[0] = document.querySelector("#number1").value;
    user_num[1] = document.querySelector("#number2").value;
    user_num[2] = document.querySelector("#number3").value;



    let strike = 0;
    let ball = 0;
    let out = 0;

    if ((user_num[0] !== "") && (user_num[1] !== "") && (user_num[2] !== "")) {

        for (let i = 0; i < 3; i++) {
            user_num[i] = Number(user_num[i]);
        }


        for (let i = 0; i < 3; i++) {
            for (let j = 0; j < 3; j++) {

                if (user_num[i] === num[j]) {
                    if (i === j) {
                        strike += 1;
                    }
                    else {
                        ball += 1;
                    }

                }

            }

        }
        if (strike === 0 && ball === 0) {
            out = 1;
        }

    }
    else {
        resetInput();
        return;
    }

    leftAttempts--;
    attempts.textContent = leftAttempts;
    resultDisplay(strike, ball, out);

    return;
}

function resultDisplay(strike, ball, out) {

    let result = document.querySelector("#results");
    let newDiv = document.createElement("div");
    newDiv.style.margin = "15px 0";
    if (strike === 0 && ball === 0) {
    newDiv.innerHTML = `<span class="out num-result">O</span>`;
} else {
    newDiv.innerHTML = `
        ${strike}<span class="strike num-result">S</span>
        ${ball}<span class="ball num-result">B</span>
    `;
}

    result.appendChild(newDiv);

    const img = document.querySelector("#game-result-img");
    const btn = document.querySelector(".submit-button");

    if (strike === 3) {
        img.src = "success.png";
        btn.disabled = true;
    } else if (leftAttempts === 0) {
        img.src = "fail.png";
        btn.disabled = true;
    }



}



