document.addEventListener("DOMContentLoaded", function () {

    // Find both Django formsets on the page.
    const formsets = document.querySelectorAll("[data-formset]");

    formsets.forEach(function (section) {

        const formList = document.getElementById(
            section.dataset.formListId
        );

        const template = document.getElementById(
            section.dataset.templateId
        );

        const addButton = document.getElementById(
            section.dataset.addButtonId
        );

        const totalForms = document.getElementById(
            section.dataset.totalFormsId
        );


        // ADD A NEW FORM
        addButton.addEventListener("click", function () {

            // Get the next available form index.
            const formIndex = parseInt(totalForms.value, 10);

            // Copy the empty form template.
            let newForm = template.innerHTML;

            // Replace Django's placeholder with the correct index.
            newForm = newForm.replace(/__prefix__/g, formIndex);

            // Add the new form to the page.
            formList.insertAdjacentHTML("beforeend", newForm);

            // Update Django's form count.
            totalForms.value = formIndex + 1;

            // Update instruction numbers if necessary.
            renumberInstructions();

        });


        // REMOVE A FORM
        formList.addEventListener("click", function (event) {

            const removeButton = event.target.closest("[data-remove-form]");

            if (!removeButton) {
                return;
            }

            const formRow = removeButton.closest("[data-form-row]");

            if (!formRow) {
                return;
            }

            // Find Django's DELETE checkbox.
            const deleteCheckbox = formRow.querySelector(
                'input[name$="-DELETE"]'
            );

            if (deleteCheckbox) {

                // Tell Django this form should be deleted.
                deleteCheckbox.checked = true;

                // Hide the row from the user.
                formRow.hidden = true;

            } else {

                // Fallback if a DELETE field is unavailable.
                formRow.remove();

            }

            // Update instruction numbers.
            renumberInstructions();

        });


        // RENUMBER INSTRUCTIONS
        function renumberInstructions() {

            if (section.dataset.formsetType !== "instructions") {
                return;
            }

            const instructionRows = formList.querySelectorAll(
                ".instruction-row"
            );

            let number = 1;

            instructionRows.forEach(function (row) {

                // Ignore rows that have been removed.
                if (row.hidden) {
                    return;
                }

                const numberDisplay = row.querySelector(
                    ".instruction-number"
                );

                if (numberDisplay) {
                    numberDisplay.textContent = number;
                    number++;
                }

            });

        }

    });

});
