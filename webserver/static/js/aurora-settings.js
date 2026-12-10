// Store default values
let defaultSettings = {
    brightness: -11,
    saturation: 255,
    contrast: 130,
    hue: 0,
    gamma: 1.0,
    dark_threshold: 20
};

// Initialize sliders first, then load config
$(document).ready(function() {
    // Initialize all sliders before loading config
    $('#hdmi_brightness').slider();
    $('#hdmi_saturation').slider();
    $('#hdmi_contrast').slider();
    $('#hdmi_hue').slider();
    $('#aurora_gamma').slider();
    $('#aurora_dark_threshold').slider();
    $('#aurora_edge_percent').slider();
    
    // Now load the config values
    loadCurrentConfig();
    // Load saved presets into the dropdown
    loadPresets();
});

// Extension selector change
$('#extension_selector').on('change', function(event) {
    const extensionName = $(this).val();
    $.ajax({
        url: "/update_extension",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({extension_name: extensionName}),
        success: function(response) {
            if (response.status === "ok") {
                showMessage("Extension changed successfully!", "success");
                // Refresh preview after extension change
                setTimeout(refreshPreview, 500);
            }
        },
        error: function(xhr, status, error) {
            showMessage("Error changing extension: " + error, "error");
        }
    });
});

// System toggle
$('#toggle_aurora_enabled').on('change', function() {
    const isEnabled = $(this).is(':checked');
    $.ajax({
        url: "/update_config",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({enabled: isEnabled}),
        success: function(response) {
            if (response.status === "ok") {
                showMessage(response.message, "success");
            }
        },
        error: function(xhr, status, error) {
            showMessage("Error toggling system: " + error, "error");
        }
    });
});

// Refresh preview button
$('#refresh_preview_button').on('click', function(event) {
    event.preventDefault();
    refreshPreview();
});

function refreshPreview() {
    // Trigger screenshot generation
    $.ajax({
        url: "/screenshot",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({}),
        success: function(response) {
            if (response.status === "ok") {
                // Reload image with cache buster
                const timestamp = new Date().getTime();
                $('#preview_screenshot').attr('src', '/load_screenshot?t=' + timestamp);
            }
        }
    });
}

function refreshPreview() {
    // Trigger screenshot generation
    $.ajax({
        url: "/screenshot",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({}),
        success: function(response) {
            if (response.status === "ok") {
                // Reload image with cache buster
                const timestamp = new Date().getTime();
                $('#preview_screenshot').attr('src', '/load_screenshot?t=' + timestamp);
            }
        },
        error: function(xhr, status, error) {
            console.log("Screenshot refresh failed (this is normal if Aurora is off):", error);
        }
    });
}

function loadCurrentConfig() {
    $.ajax({
        url: "/get_config",
        method: "GET",
        contentType: "application/json",
        success: function(response) {
            if (response.status === "success") {
                const config = response.config;
                
                // Update sliders with current values (sliders are already initialized)
                $('#hdmi_brightness').slider('setValue', config.hdmi.brightness);
                $('#hdmi_saturation').slider('setValue', config.hdmi.saturation);
                $('#hdmi_contrast').slider('setValue', config.hdmi.contrast);
                $('#hdmi_hue').slider('setValue', config.hdmi.hue);
                $('#aurora_gamma').slider('setValue', config.aurora.gamma);
                $('#aurora_dark_threshold').slider('setValue', config.aurora.dark_threshold);
                $('#aurora_edge_percent').slider('setValue', (config.aurora.edge_percent != null ? config.aurora.edge_percent : 3));
                
                // Update value displays
                updateValueDisplays();
            }
        },
        error: function(xhr, status, error) {
            showMessage("Error loading configuration: " + error, "error");
        }
    });
}

function updateValueDisplays() {
    $('#brightness_value').text($('#hdmi_brightness').slider('getValue'));
    $('#saturation_value').text($('#hdmi_saturation').slider('getValue'));
    $('#contrast_value').text($('#hdmi_contrast').slider('getValue'));
    $('#hue_value').text($('#hdmi_hue').slider('getValue'));
    $('#gamma_value').text($('#aurora_gamma').slider('getValue'));
    $('#dark_threshold_value').text($('#aurora_dark_threshold').slider('getValue'));
    $('#edge_percent_value').text($('#aurora_edge_percent').slider('getValue'));
}

// Update value displays when sliders move
$('#hdmi_brightness').on("slide", function(event) {
    $('#brightness_value').text(event.value);
});

$('#hdmi_saturation').on("slide", function(event) {
    $('#saturation_value').text(event.value);
});

$('#hdmi_contrast').on("slide", function(event) {
    $('#contrast_value').text(event.value);
});

$('#hdmi_hue').on("slide", function(event) {
    $('#hue_value').text(event.value);
});

$('#aurora_gamma').on("slide", function(event) {
    $('#gamma_value').text(event.value);
});

$('#aurora_dark_threshold').on("slide", function(event) {
    $('#dark_threshold_value').text(event.value);
});

$('#aurora_edge_percent').on("slide", function(event) {
    $('#edge_percent_value').text(event.value);
});

// Save button click
$('#save_settings_button').on("click", function(event) {
    event.preventDefault();
    
    const settings = {
        brightness: parseInt($('#hdmi_brightness').slider('getValue')),
        saturation: parseInt($('#hdmi_saturation').slider('getValue')),
        contrast: parseInt($('#hdmi_contrast').slider('getValue')),
        hue: parseInt($('#hdmi_hue').slider('getValue')),
        gamma: parseFloat($('#aurora_gamma').slider('getValue')),
        dark_threshold: parseInt($('#aurora_dark_threshold').slider('getValue')),
        edge_percent: parseInt($('#aurora_edge_percent').slider('getValue'))
    };
    
    $.ajax({
        url: "/update_aurora_config",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify(settings),
        success: function(response) {
            if (response.status === "success") {
                showMessage("Settings saved successfully!", "success");
                // Refresh preview to show changes
                setTimeout(refreshPreview, 300);
            } else {
                showMessage("Error saving settings: " + response.message, "error");
            }
        },
        error: function(xhr, status, error) {
            showMessage("Error: " + error, "error");
        }
    });
});

// Reset button click
$('#reset_button').on("click", function(event) {
    event.preventDefault();
    
    if (confirm("Are you sure you want to reset all settings to defaults?")) {
        $('#hdmi_brightness').slider('setValue', defaultSettings.brightness);
        $('#hdmi_saturation').slider('setValue', defaultSettings.saturation);
        $('#hdmi_contrast').slider('setValue', defaultSettings.contrast);
        $('#hdmi_hue').slider('setValue', defaultSettings.hue);
        $('#aurora_gamma').slider('setValue', defaultSettings.gamma);
        $('#aurora_dark_threshold').slider('setValue', defaultSettings.dark_threshold);
        
        updateValueDisplays();
        showMessage("Settings reset to defaults. Click 'Save Settings' to apply.", "info");
    }
});

function showMessage(message, type) {
    const alertBox = $('#status_message');
    const alertText = $('#status_text');
    
    // Set message
    alertText.text(message);
    
    // Set color based on type
    alertBox.removeClass('bg-blue-dark bg-red-dark bg-green-dark bg-orange-dark');
    if (type === "success") {
        alertBox.addClass('bg-green-dark');
        alertBox.find('.alert-icon i').attr('class', 'fa fa-check-circle');
    } else if (type === "error") {
        alertBox.addClass('bg-red-dark');
        alertBox.find('.alert-icon i').attr('class', 'fa fa-exclamation-triangle');
    } else if (type === "info") {
        alertBox.addClass('bg-blue-dark');
        alertBox.find('.alert-icon i').attr('class', 'fa fa-info-circle');
    }
    
    // Show and auto-hide after 3 seconds
    alertBox.fadeIn();
    setTimeout(function() {
        alertBox.fadeOut();
    }, 3000);
}


// ===================== Config Presets =====================
function loadPresets(selectName) {
    $.ajax({
        url: "/profiles",
        method: "GET",
        success: function (resp) {
            if (resp.status !== "success") return;
            const sel = $('#preset_select');
            sel.empty();
            const names = Object.keys(resp.profiles || {}).sort();
            if (names.length === 0) {
                sel.append('<option value="">(no presets saved)</option>');
            } else {
                names.forEach(function (n) {
                    sel.append($('<option>').val(n).text(n));
                });
                if (selectName) sel.val(selectName);
            }
        },
        error: function () { /* non-fatal */ }
    });
}

function currentSliderSettings() {
    return {
        brightness: parseInt($('#hdmi_brightness').slider('getValue')),
        saturation: parseInt($('#hdmi_saturation').slider('getValue')),
        contrast: parseInt($('#hdmi_contrast').slider('getValue')),
        hue: parseInt($('#hdmi_hue').slider('getValue')),
        gamma: parseFloat($('#aurora_gamma').slider('getValue')),
        dark_threshold: parseInt($('#aurora_dark_threshold').slider('getValue')),
        edge_percent: parseInt($('#aurora_edge_percent').slider('getValue'))
    };
}

$('#save_preset_button').on('click', function (event) {
    event.preventDefault();
    const name = ($('#preset_name').val() || '').trim();
    if (!name) { showMessage("Enter a preset name first.", "error"); return; }
    $.ajax({
        url: "/save_profile",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({ name: name, settings: currentSliderSettings() }),
        success: function (resp) {
            if (resp.status === "success") {
                showMessage(resp.message, "success");
                $('#preset_name').val('');
                loadPresets(name);
            } else {
                showMessage(resp.message || "Error saving preset.", "error");
            }
        },
        error: function (x, s, err) { showMessage("Error saving preset: " + err, "error"); }
    });
});

$('#apply_preset_button').on('click', function (event) {
    event.preventDefault();
    const name = $('#preset_select').val();
    if (!name) { showMessage("No preset selected.", "error"); return; }
    $.ajax({
        url: "/apply_profile",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({ name: name }),
        success: function (resp) {
            if (resp.status === "success") {
                showMessage("Applied preset: " + name, "success");
                // reflect the applied values in the sliders
                loadCurrentConfig();
                setTimeout(refreshPreview, 300);
            } else {
                showMessage(resp.message || "Error applying preset.", "error");
            }
        },
        error: function (x, s, err) { showMessage("Error applying preset: " + err, "error"); }
    });
});

$('#delete_preset_button').on('click', function (event) {
    event.preventDefault();
    const name = $('#preset_select').val();
    if (!name) { showMessage("No preset selected.", "error"); return; }
    if (!confirm("Delete preset '" + name + "'?")) return;
    $.ajax({
        url: "/delete_profile",
        method: "POST",
        contentType: "application/json",
        data: JSON.stringify({ name: name }),
        success: function (resp) {
            if (resp.status === "success") {
                showMessage("Deleted preset: " + name, "success");
                loadPresets();
            }
        },
        error: function (x, s, err) { showMessage("Error deleting preset: " + err, "error"); }
    });
});
