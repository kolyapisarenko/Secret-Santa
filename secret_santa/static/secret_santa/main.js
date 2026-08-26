document.addEventListener("DOMContentLoaded", () => {
    const addBtn = document.getElementById("add-form-btn");
    const container = document.getElementById("form-container");
    const template = document.getElementById("empty-form-template");
    const totalFormInput = document.getElementById("id_form-TOTAL_FORMS");

    if (addBtn && totalFormInput && container && template) {
        addBtn.addEventListener('click', () => {
            const currentFormIndex = parseInt(totalFormInput.value, 10);
            
            const newFormHtml = template.innerHTML
                .replace(/__prefix__/g, currentFormIndex)
                .replace(/__prefix_num__/g, currentFormIndex + 1);

            container.insertAdjacentHTML('beforeend', newFormHtml);
            totalFormInput.value = currentFormIndex + 1;
        });
    }

    document.querySelectorAll('input[name="mode-toggle"]').forEach((radio) => {
        radio.addEventListener('change', (event) => {
            document.querySelectorAll('.mode-content').forEach((content) => {
                content.classList.remove('active');
            });

            const selectedModeId = event.target.id;
            const targetContent = document.getElementById(`content-${selectedModeId}`);
            if (targetContent) {
                targetContent.classList.add('active');
            }
        });
    });
});