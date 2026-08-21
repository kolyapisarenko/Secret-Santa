const addBtn = document.getElementById("add-form-btn");
const container = document.getElementById("form-container");
const template = document.getElementById("empty-form-template");

const totalFormInput = document.getElementById("id_form-TOTAL_FORMS");

addBtn.addEventListener('click', () => {
    const currentFormIndex = parseInt(totalFormInput.value);
    const newFormHtml = template.innerHTML.replace(/__prefix__/g, currentFormIndex);
    container.insertAdjacentHTML('beforeend', newFormHtml)
    totalFormInput.value = currentFormIndex + 1;
});