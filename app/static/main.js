document.addEventListener('DOMContentLoaded', function () {
    updateDoorsMonitored(currentFloor);

    const svg = document.querySelector('#svg-floor-' + currentFloor);
    if (!svg) return;

    const panZoom = svgPanZoom(svg, {
        zoomEnabled: true,
        controlIconsEnabled: false,
        fit: true,
        center: true,
        minZoom: 0.5,
        maxZoom: 5,
        panEnabled: true,
        dblClickZoomEnabled: true,
        mouseWheelZoomEnabled: true
    });

    document.getElementById('zoom-in').onclick = () => panZoom.zoomIn();
    document.getElementById('zoom-out').onclick = () => panZoom.zoomOut();
    document.getElementById('reset-view').onclick = () => {
        panZoom.resetZoom();
        panZoom.center();
    };

    // Enhanced window resize handler with debouncing
    let resizeTimeout;
    window.addEventListener('resize', () => {
        clearTimeout(resizeTimeout);
        resizeTimeout = setTimeout(() => {
            // Handle SVG pan-zoom resize
            if (panZoom) {
                panZoom.resize();
                panZoom.fit();
                panZoom.center();
            }
            
            // Handle responsive layout adjustments
            handleResponsiveLayout();
        }, 150); // Debounce resize events
    });

    // Function to handle responsive layout changes
    function handleResponsiveLayout() {
        const isMobile = window.innerWidth <= 768;
        const isTablet = window.innerWidth <= 1024 && window.innerWidth > 768;
        
        // Handle sidebar responsiveness
        handleSidebarResponsive(isMobile);
        
        // Handle dashboard bubbles layout
        handleBubblesLayout(isMobile, isTablet);
        
        // Handle SVG container sizing
        handleSVGContainerResize(isMobile, isTablet);
        
        // Handle coordinate display positioning
        handleCoordinateDisplay(isMobile);
    }

    // Handle sidebar responsive behavior
    function handleSidebarResponsive(isMobile) {
        const sidebar = document.querySelector('.sidebar');
        const mainContent = document.querySelector('.main-content');
        
        if (sidebar && mainContent) {
            if (isMobile) {
                // On mobile, hide sidebar by default and make it overlay
                sidebar.style.transform = 'translateX(-100%)';
                sidebar.style.position = 'fixed';
                sidebar.style.zIndex = '1050';
                mainContent.style.marginLeft = '0';
                mainContent.style.width = '100%';
                
                // Add mobile sidebar toggle if not exists
                addMobileSidebarToggle();
            } else {
                // On desktop, show sidebar normally
                sidebar.style.transform = 'translateX(0)';
                sidebar.style.position = 'fixed';
                sidebar.style.zIndex = '100';
                mainContent.style.marginLeft = '250px';
                mainContent.style.width = 'calc(100% - 250px)';
                
                // Remove mobile toggle if exists
                removeMobileSidebarToggle();
            }
        }
    }

    // Add mobile sidebar toggle button
    function addMobileSidebarToggle() {
        if (document.querySelector('.mobile-sidebar-toggle')) return;
        
        // Create overlay
        const overlay = document.createElement('div');
        overlay.className = 'sidebar-overlay';
        overlay.onclick = () => closeMobileSidebar();
        document.body.appendChild(overlay);
        
        const toggleBtn = document.createElement('button');
        toggleBtn.className = 'mobile-sidebar-toggle btn btn-primary';
        toggleBtn.innerHTML = '<i class="fas fa-bars"></i>';
        toggleBtn.style.cssText = `
            position: fixed;
            top: 80px;
            left: 10px;
            z-index: 1060;
            width: 40px;
            height: 40px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 2px 10px rgba(0,0,0,0.3);
            transition: all 0.3s ease;
        `;
        
        toggleBtn.onclick = () => {
            const sidebar = document.querySelector('.sidebar');
            const overlay = document.querySelector('.sidebar-overlay');
            const isOpen = sidebar.style.transform === 'translateX(0px)';
            
            if (isOpen) {
                closeMobileSidebar();
            } else {
                openMobileSidebar();
            }
        };
        
        document.body.appendChild(toggleBtn);
    }
    
    // Open mobile sidebar
    function openMobileSidebar() {
        const sidebar = document.querySelector('.sidebar');
        const overlay = document.querySelector('.sidebar-overlay');
        const toggleBtn = document.querySelector('.mobile-sidebar-toggle');
        
        if (sidebar) sidebar.style.transform = 'translateX(0)';
        if (overlay) overlay.classList.add('show');
        if (toggleBtn) {
            toggleBtn.innerHTML = '<i class="fas fa-times"></i>';
            toggleBtn.style.left = '260px'; // Move button when sidebar is open
        }
        
        // Prevent body scroll when sidebar is open
        document.body.style.overflow = 'hidden';
    }
    
    // Close mobile sidebar
    function closeMobileSidebar() {
        const sidebar = document.querySelector('.sidebar');
        const overlay = document.querySelector('.sidebar-overlay');
        const toggleBtn = document.querySelector('.mobile-sidebar-toggle');
        
        if (sidebar) sidebar.style.transform = 'translateX(-100%)';
        if (overlay) overlay.classList.remove('show');
        if (toggleBtn) {
            toggleBtn.innerHTML = '<i class="fas fa-bars"></i>';
            toggleBtn.style.left = '10px'; // Reset button position
        }
        
        // Restore body scroll
        document.body.style.overflow = '';
    }

    // Remove mobile sidebar toggle button
    function removeMobileSidebarToggle() {
        const toggleBtn = document.querySelector('.mobile-sidebar-toggle');
        const overlay = document.querySelector('.sidebar-overlay');
        
        if (toggleBtn) {
            toggleBtn.remove();
        }
        if (overlay) {
            overlay.remove();
        }
        
        // Restore body scroll
        document.body.style.overflow = '';
    }

    // Handle dashboard bubbles responsive layout
    function handleBubblesLayout(isMobile, isTablet) {
        const bubblesContainer = document.querySelector('.dashboard-bubbles');
        if (!bubblesContainer) return;
        
        if (isMobile) {
            bubblesContainer.style.flexDirection = 'column';
            bubblesContainer.style.gap = '0.5rem';
        } else if (isTablet) {
            bubblesContainer.style.flexDirection = 'row';
            bubblesContainer.style.flexWrap = 'wrap';
            bubblesContainer.style.gap = '0.75rem';
        } else {
            bubblesContainer.style.flexDirection = 'row';
            bubblesContainer.style.flexWrap = 'wrap';
            bubblesContainer.style.gap = '1rem';
        }
    }

    // Handle SVG container responsive sizing
    function handleSVGContainerResize(isMobile, isTablet) {
        const svgContainer = document.querySelector('.svg-container');
        if (!svgContainer) return;
        
        if (isMobile) {
            svgContainer.style.width = '100%';
            svgContainer.style.height = '50vh';
            svgContainer.style.minHeight = '300px';
            svgContainer.style.maxHeight = '60vh';
        } else if (isTablet) {
            svgContainer.style.width = '100%';
            svgContainer.style.height = '60vh';
            svgContainer.style.minHeight = '400px';
            svgContainer.style.maxHeight = '70vh';
        } else {
            svgContainer.style.width = '700px';
            svgContainer.style.height = '600px';
            svgContainer.style.minHeight = 'auto';
            svgContainer.style.maxHeight = 'none';
        }
    }

    // Handle coordinate display responsive positioning
    function handleCoordinateDisplay(isMobile) {
        const coordDisplay = document.querySelector('.coordinate-display');
        if (!coordDisplay) return;
        
        if (isMobile) {
            coordDisplay.style.fontSize = '11px';
            coordDisplay.style.width = '130px';
            coordDisplay.style.padding = '6px 10px';
            coordDisplay.style.right = '5px';
            coordDisplay.style.top = '5px';
        } else {
            coordDisplay.style.fontSize = '14px';
            coordDisplay.style.width = '200px';
            coordDisplay.style.padding = '10px 15px';
            coordDisplay.style.right = '15px';
            coordDisplay.style.top = '15px';
        }
    }

    // Initialize responsive layout on page load
    handleResponsiveLayout();
    
    // Add touch event handling for mobile devices
    let touchStartX = 0;
    let touchEndX = 0;
    
    // Handle swipe gestures for mobile sidebar
    document.addEventListener('touchstart', (e) => {
        touchStartX = e.changedTouches[0].screenX;
    });
    
    document.addEventListener('touchend', (e) => {
        touchEndX = e.changedTouches[0].screenX;
        handleSwipeGesture();
    });
    
    function handleSwipeGesture() {
        const isMobile = window.innerWidth <= 768;
        if (!isMobile) return;
        
        const swipeThreshold = 50;
        const swipeDistance = touchEndX - touchStartX;
        
        // Swipe right to open sidebar (from left edge)
        if (swipeDistance > swipeThreshold && touchStartX < 50) {
            const sidebar = document.querySelector('.sidebar');
            if (sidebar && sidebar.style.transform === 'translateX(-100%)') {
                openMobileSidebar();
            }
        }
        
        // Swipe left to close sidebar
        if (swipeDistance < -swipeThreshold && touchStartX > 200) {
            const sidebar = document.querySelector('.sidebar');
            if (sidebar && sidebar.style.transform === 'translateX(0px)') {
                closeMobileSidebar();
            }
        }
    }
    
    // Handle orientation change
    window.addEventListener('orientationchange', () => {
        setTimeout(() => {
            handleResponsiveLayout();
            // Close mobile sidebar on orientation change
            if (window.innerWidth <= 768) {
                closeMobileSidebar();
            }
        }, 100);
    });

    const doorIdsByFloor = {
        '1': ["Front-Lobby-Door", "FAD-Room", "AUDITOR", "FAD-door1", "FAD-door2", "FAD-door3", "AUDITOR-door", "KMD_LIB-room", "KMD_LIB-door1", "Training-Room-door2", "Door3", "Back-Lobby-Door", "Door1", "Door2", "PANTRY", "Conference-Room", "path21", "KMD_LIB-door2", "Training-Room-door1"],
        '2': ["ESG-LAB", "PEDRO", "Door1", "RDD-CONFERENCE-ROOM", "RDD-STAFF-AREA-door2", "DIvAs", "RDD-STAFF-AREA2", "RDD-STAFF-AREA-door1", "RDD-CHIEF", "RDD-STAFF-AREA1", "RDD-ENTRANCE-and-STAFF-AREA", "OD-BOARD-ROOM-door2", "OD-RECORDS_PANTRY", "OD-RECORDS-door", "Door2", "DIRECTORS-OFFICE", "OD-STAFF-AREA", "TLO-AREA-door1", "SSED-CONFERENCE-ROOM", "PM-AREA-door2", "PM-AREA-door1", "SSED-RECORDS", "SSED-DiVa", "SSED-CHIEF", "SSED-STORAGE", "Door3", "ESG-LAB-door", "ESG-STAFF-Room", "TLO-AREA-door2", "OD-BOARD-ROOM-door1"],
        '3': ["TERRACE-Door", "HALLWAY-door1", "HALLWAY-door2", "door3", "CSD-COMPUTER-LAB-door1", "door1", "door2", "CSD-CONFERENCE-ROOM", "CSD-COMPUTER-LAB-door4", "CSD-CHIEF", "CSD-COMPUTER-LAB-door3", "CSD-COMPUTER-LAB-door2"],
        '4': ["room-409", "room-406", "room-405"]
    };

    const doorIds = doorIdsByFloor[currentFloor] || [];
    let doorStatuses = {};

    const statusColors = {
        open: '#28a745',
        closed: '#dc3545',
        locked: '#007bff',
        alert: '#ffc107'
    };

    function filterDoors() {
        const searchTerm = document.getElementById('door-search').value.toLowerCase();
        const openFilter = document.getElementById('filter-open').checked;
        const closedFilter = document.getElementById('filter-closed').checked;
        const lockedFilter = document.getElementById('filter-locked').checked;
        const alertFilter = document.getElementById('filter-alert').checked;

        const isAnyFilterActive = openFilter || closedFilter || lockedFilter || alertFilter;

        doorIds.forEach(doorId => {
            const door = svg.querySelector('#' + CSS.escape(doorId));
            if (!door) return;

            const status = doorStatuses[doorId] || 'unknown';
            const nameMatch = doorId.toLowerCase().includes(searchTerm);

            let statusMatch = !isAnyFilterActive;
            if (isAnyFilterActive) {
                statusMatch = (openFilter && status === 'open') ||
                              (closedFilter && status === 'closed') ||
                              (lockedFilter && status === 'locked') ||
                              (alertFilter && status === 'alert');
            }

            if (nameMatch && statusMatch) {
                door.style.display = '';
                door.setAttribute('stroke', searchTerm ? '#00FF00' : (statusColors[status] || '#000'));
            } else {
                door.style.display = 'none';
            }
        });
    }

    fetch(`/api/doors/${currentFloor}`)
        .then(response => response.json())
        .then(data => {
            doorStatuses = data;
            initializeDoors();
            filterDoors();
        })
        .catch(error => console.error('Failed to load door data:', error));

    // Filter event bindings
    document.getElementById('door-search').addEventListener('input', filterDoors);
    ['filter-open', 'filter-closed', 'filter-locked', 'filter-alert'].forEach(id =>
        document.getElementById(id).addEventListener('change', filterDoors)
    );

    // WebSocket: Real-time updates
    if ('WebSocket' in window) {
        const socket = new WebSocket('ws://' + location.host + '/ws');

        socket.onmessage = function (event) {
            const eventLog = document.getElementById('event-log');
            const data = JSON.parse(event.data);

            const newEvent = document.createElement('li');
            newEvent.textContent = `Door ${data.door_id} is now ${data.status}`;

            if (eventLog.firstChild?.textContent === 'No events yet.') {
                eventLog.innerHTML = '';
            }

            eventLog.prepend(newEvent);
            while (eventLog.children.length > 5) {
                eventLog.removeChild(eventLog.lastChild);
            }

            // Real-time door color update
            doorStatuses[data.door_id] = data.status;
            const doorElement = svg.querySelector('#' + CSS.escape(data.door_id));
            if (doorElement) {
                const color = statusColors[data.status] || '#000';
                doorElement.setAttribute('stroke', color);
                $(doorElement).popover('dispose');
                $(doorElement).popover({
                    title: `Door: ${data.door_id}`,
                    content: `Status: ${data.status}`,
                    trigger: 'hover',
                    placement: 'top',
                    container: 'body'
                });
            }
        };
    }
});
