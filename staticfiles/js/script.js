// =====================================
// SERVICE SEARCH
// =====================================

const searchInput = document.getElementById("serviceSearch");

if (searchInput) {

    searchInput.addEventListener("keyup", function () {

        const value = this.value.toLowerCase();

        const cards = document.querySelectorAll(".service-item");

        cards.forEach((card) => {

            const name = card.querySelector(".service-name")
                .innerText
                .toLowerCase();

            if (name.includes(value)) {

                card.style.display = "";

            } else {

                card.style.display = "none";

            }

        });

    });

}



// =====================================
// SCROLL TO TOP BUTTON
// =====================================

const scrollBtn = document.getElementById("scrollTopBtn");

if (scrollBtn) {

    window.addEventListener("scroll", () => {

        if (window.scrollY > 300) {

            scrollBtn.style.display = "block";

        } else {

            scrollBtn.style.display = "none";

        }

    });

    scrollBtn.addEventListener("click", () => {

        window.scrollTo({

            top: 0,

            behavior: "smooth"

        });

    });

}
window.addEventListener("load", function(){

    const loader = document.getElementById("loader");

    if(loader){

        loader.style.display="none";

    }

});
window.scrollTo({
behavior:"smooth"
});