import { getFormParams, resetErrorsForm } from './baseForm.js';

window.addEventListener('load', _ => {

    let userAccountForm = document.querySelector('form.create-user-account-form');
    if(userAccountForm instanceof HTMLFormElement){

        // when form submit.
        userAccountForm.addEventListener('submit', (evnt) => {
            evnt.preventDefault();

            // call end-point to create account.
            fetch(`${window.location.origin}/user/createAccount`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(getFormParams(evnt.target))
            })
                .then(responce => responce.json())
                .then(data => {

                    // errors.
                    if(data.detail !== undefined){
                        resetErrorsForm(evnt.target, data.detail);
                        return;
                    }

                    console.log(data);

                })
                .catch(error => console.error(error));

        });
    }

});

