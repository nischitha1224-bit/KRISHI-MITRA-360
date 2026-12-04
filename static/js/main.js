/**
 * KRISHI MITRA 360° - Main Interactive JavaScript
 * Team: BhoomiByte | Hackathon: INVENTRON 2026
 */

document.addEventListener('DOMContentLoaded', function() {
    // Mobile Sidebar Toggle
    const sidebarToggle = document.getElementById('kmSidebarToggle');
    const sidebar = document.getElementById('kmSidebar');

    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function() {
            sidebar.classList.toggle('show');
        });

        // Close sidebar when clicking outside on mobile
        document.addEventListener('click', function(e) {
            if (window.innerWidth < 992) {
                if (!sidebar.contains(e.target) && !sidebarToggle.contains(e.target) && sidebar.classList.contains('show')) {
                    sidebar.classList.remove('show');
                }
            }
        });
    }

    // Mark Notification as Read
    window.markNotificationRead = function(noteId, element) {
        fetch(`/api/notification/read/${noteId}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success && element) {
                element.classList.remove('bg-light');
                const badge = document.getElementById('kmNotificationBadge');
                if (badge) {
                    let count = parseInt(badge.textContent) - 1;
                    if (count <= 0) {
                        badge.style.display = 'none';
                    } else {
                        badge.textContent = count;
                    }
                }
            }
        })
        .catch(err => console.error('Notification error:', err));
    };

    // Upvote Community Post
    window.likePost = function(postId, button) {
        fetch(`/community/like/${postId}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const countSpan = button.querySelector('.like-count');
                if (countSpan) {
                    countSpan.textContent = data.likes;
                }
                button.classList.add('text-success');
                button.disabled = true;
            }
        })
        .catch(err => console.error('Like error:', err));
    };

    // Consult Expert Action
    window.requestExpertConsult = function(scanId, btn) {
        if (!confirm('Do you want to send your disease scan details to UAS Bangalore KVK agricultural experts?')) {
            return;
        }
        btn.disabled = true;
        btn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Connecting...';

        fetch(`/api/consult-expert/${scanId}`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        })
        .then(res => res.json())
        .then(data => {
            if (data.success) {
                btn.className = 'btn btn-success btn-sm';
                btn.innerHTML = '<i class="fa-solid fa-check me-2"></i>Consultation Requested';
                alert(data.message);
            }
        })
        .catch(err => {
            btn.disabled = false;
            btn.innerHTML = '<i class="fa-solid fa-user-doctor me-2"></i>Consult Agricultural Expert';
            alert('Could not submit request. Please try again.');
        });
    };

    // Auto-hide alert toasts after 5 seconds
    setTimeout(function() {
        const alerts = document.querySelectorAll('.alert-dismissible');
        alerts.forEach(function(alert) {
            const bsAlert = bootstrap.Alert.getInstance(alert);
            if (bsAlert) {
                bsAlert.close();
            }
        });
    }, 5500);
});
