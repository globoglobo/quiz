window.qaInit = function() {
    const qaItems = document.querySelectorAll('.qa-item');
    qaItems.forEach(item => {
        const question = item.querySelector('.qa-question');
        question.addEventListener('click', function() {
            // Close others
            qaItems.forEach(i => {
                if (i !== item) i.classList.remove('active');
            });
            // Toggle this one
            item.classList.toggle('active');
        });
    });
};
// Initialize on DOMContentLoaded for static content
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', window.qaInit);
} else {
    window.qaInit();
} 