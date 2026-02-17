# Dashboards for the Display HAT Mini

These applications run real-time dashboards that display simple data and statistics for things like servers, weather, and news headlines. The dashboards are designed for the Display HAT Mini (although there is a desktop mode), which can be attached to any Pi model with a 40-pin GPIO header layout.

# Requirements

- A powered Raspberry Pi with a 40-pin GPIO Header, with the Raspberry Pi OS (or similar) installed
- A Display HAT Mini
- A wireless access point to connect your Raspberry Pi to
- Some python libraries (see requirements.txt and 'Setup' below)

# Setup

Any of the dashboards will first require this same setup after cloning the repository.

First, run `sudo raspi-config nonint do_spi 0` on your raspberry pi so that the HAT display can interface with it.

You may need a virtual environment on your pi for the python libraries. For this you can create it with:

```
cd /path/to/displayhat-dashboards/
python -m venv .venv
```
and activate it with `source .venv/bin/activate`.

Now you can run `pip install -r requirements.txt` to obtain the libraries. If this doesn't work, try explicitly using the virtual environment's version of python with `.venv/bin/python -m pip install -r requirements.txt`, and if the displayhatmini module still fails to install, you can follow the installation instructions on their official page and run their installATION script from the latest development library.

Once the virtual environment is set up with all the libraries installed, you should be able to start up a dashboard by just doing `python -m dashboards.dashboard-name.dashboard`. (if this doesn't work, explicitly use the virtual environment's python installation, e.x. `.venv/bin/python -m dashboards.daily_news.dashboard`)

Additionally: Most linux distributions come with the fonts used, but if you don't have them (or if you wish to use another font/have fonts located elsewhere), make sure to change the font path under `/utils/utils.py`. If fonts ever fail to load, this won't impact the functionality of the dashboards, it will just look different.

# Startup Functionality (systemctl)

If you want a dashboard to display every time your pi is powered on, you only need to do the setup for the service once (requires sudo permissions):

First, make sure to edit `dashboard-startup.service` and `startup.sh` for the dashboard you want to use, and ensure that they use the correct user, paths, and virtual environment. Look at the comments to see which lines to edit. Then you can do the following:

```
cd /displayhat-dashboards/
sudo cp dashboard-startup.service /etc/systemd/system/
sudo systemctl enable dashboard-startup.service
sudo systemctl daemon-reload
sudo reboot
```

If you want to switch to another dashboard, simply edit the path to the dashboard you want to use in `startup.sh` and repeat this process again. You can also do `sudo systemctl disable dashboard-startup.service` to stop autostartup entirely.

# Flags

Some dashboards have more flags, but all of them have the `--debug` flag.

`--debug` Runs in debug mode, which renders the dashboard for computers (development only). Will not work with the display HAT using this setting.

# Acknowledgements

The Display HAT Mini and its library are created and owned by Pimoroni. 

The images from /dashboards/daily_news/img/ are owned by Twemoji/Twitter.

The news RSS feed used in /dashboards/daily_news/dashboard.py is maintained by CityNews: https://toronto.citynews.ca/feed/

The weather API used in /dashboards/daily_news/dashboard.py is owned by Open-Meteo: https://open-meteo.com/en/about

The camera API used in /dashboards/daily_news/dashboard.py is owned by 511Ontario: https://511on.ca/