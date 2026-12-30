
// to get input parameters (obj key-value) from a form (HTMLFormElement).
export function getFormParams(form){
    if(form instanceof HTMLFormElement)
        return Array.from(form.elements)
            .filter((e) => e.hasAttribute('name'))
            .map((e) => [e.getAttribute('name'), e.value])
            .reduce((acc, e) => {
                acc[e[0]] = e[1];
                return acc;
            }, {});
    throw Error('type exception');
}

// reset (remove and re-apply) errors in dom form.
export function resetErrorsForm(form, errorDetails){
    if(
        form instanceof HTMLFormElement &&
        errorDetails instanceof Array
    ){
        console.log('d');

        // remove previous errors dom.
        Array.from(form.querySelectorAll('.line-errors')).forEach(e => e.innerHTML = '');
    
        // apply new errors dom.
        errorDetails.forEach(error => {
            let lineError = form.querySelector(`.form-line:has(*[name="${error.loc[1]}"]) + .line-errors`);
            console.log(lineError)
            let pError = lineError.appendChild(document.createElement('p'));
            pError.innerText = error.msg;
        });

    }
    throw Error('type exception');
}
