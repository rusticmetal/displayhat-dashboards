# Daily Toronto News Dashboard for the Display HAT Mini

This application runs a real-time dashboard that displays current weather data, hourly news headlines, date and time, and local traffic camera feeds from Toronto. It is designed for the Display HAT Mini (although there is a desktop mode), which can be attached to any Pi model with a 40-pin GPIO header layout.

# Input

Since the Display HAT Mini features some programmable buttons, here are what the inputs do:

A - Toggles display visibility on/off (black screen)

B - Exits the dashboard application (does not turn off device)

X - Refreshes the weather data manually (Warning: do not spam this button, it querys https://api.open-meteo.com/v1/)

Y - Pauses/Resumes the current traffic camera (does not pause the rest of the application)

# Flags

`--debug` Runs in debug mode, which renders the dashboard for computers (development only). Will not work with the display HAT using this setting.

`--offline` Does not query any APIs. Displays placeholder text instead of information.

# Changing the location

If you want to customize the dashboard to a different location, start by changing the links at the top of constants.py. The open-meteo API only needs the GPS coordinates
of the location, and the RSS feed code should be mostly compatible with most other RSS news feeds. The code for the camera API will likely differ because of how the cameras are organized in the response json, so it will need to be changed to work with another camera feed API. 

# Acknowledgements

The Display HAT Mini and its library are created and owned by Pimoroni. 

The weather images are owned by Twemoji/Twitter.

The news RSS feed is maintained by CityNews: https://toronto.citynews.ca/feed/

The weather API is owned by Open-Meteo: https://open-meteo.com/en/about

The camera API is owned by 511Ontario: https://511on.ca/