function getBathValue() {
  var uiBathrooms = document.getElementsByName("uiBathrooms");
  for (var i = 0; i < uiBathrooms.length; i++) {
    if (uiBathrooms[i].checked) {
      return parseInt(uiBathrooms[i].value); 
    }
  }
  return -1; 
}

function getBHKValue() {
  var uiBHK = document.getElementsByName("uiBHK");
  for (var i = 0; i < uiBHK.length; i++) {
    if (uiBHK[i].checked) {
      return parseInt(uiBHK[i].value);  
    }
  }
  return -1; 
}

function onClickedEstimatePrice() {
  console.log("Estimate price button clicked");

  var sqft = document.getElementById("uiSqft");
  var bhk = getBHKValue();
  var bathrooms = getBathValue();
  var location = document.getElementById("uiLocations");
  var estPrice = document.getElementById("uiEstimatedPrice");

  // URL to match Flask (port 8000, route name)
  var url = "http://127.0.0.1:8000/predict_price";

  $.post(
    url,
    {
      total_sqft: parseFloat(sqft.value),
      bhk: bhk,
      bath: bathrooms,
      location: location.value
    },
    function (data, status) {
      console.log("API response:", data, status);
      if (data.estimated_price !== undefined) {
        estPrice.innerHTML =
          "<h2>" + data.estimated_price.toString() + " Lakh</h2>";
      } else if (data.error) {
        estPrice.innerHTML =
          "<h3 style='color:#b00020'>" + data.error + "</h3>";
      }
    },
    "json"
  ).fail(function (xhr, status, error) {
    console.error("API error:", status, error, "resp:", xhr.responseText);
    estPrice.innerHTML =
      "<h3 style='color:#b00020'>Error calling API</h3>";
  });
}

function onPageLoad() {
  console.log("document loaded");

  // URL to match Flask (port 8000, route name)
  var url = "http://127.0.0.1:8000/get_location_name";

  $.get(url, function (data, status) {
    console.log("got response for get_location_name request:", data, status);
    if (data && data.locations) {
      var locations = data.locations;
      var uiLocations = document.getElementById("uiLocations");
      $("#uiLocations").empty();

      // add default option
      $("#uiLocations").append(
        new Option("Choose a Location", "", true, true)
      );
      uiLocations.options[0].disabled = true;

      // fill from backend
      for (var i = 0; i < locations.length; i++) {
        var opt = new Option(locations[i], locations[i]);
        $("#uiLocations").append(opt);
      }
    }
  }).fail(function (xhr, status, error) {
    console.error("Error loading locations:", status, error, xhr.responseText);
  });
}

window.onload = onPageLoad;
