# Device Configuration Management System (DCMS)

A Django web application for managing device configurations on Raspberry Pi devices with various meters for power monitoring.

## Features

- **Raspberry Pi Management**: Add, update, and monitor multiple Raspberry Pi devices
- **Meter Device Configuration**: Manage multiple meter devices per Raspberry Pi
- **System Configuration**: Configure system parameters like reading intervals, ports, etc.
- **Configuration Deployment**: Deploy configurations to Raspberry Pi devices via SSH
- **Web Interface**: User-friendly web interface for managing all configurations
- **REST API**: Complete REST API for programmatic access
- **Admin Interface**: Django admin interface for advanced management

## Project Structure

```
device_configuration_management_system/
├── device_config_manager/          # Main Django project
│   ├── settings.py                 # Django settings
│   ├── urls.py                     # Main URL configuration
│   └── wsgi.py                     # WSGI configuration
├── device_manager/                 # Django app for device management
│   ├── models.py                   # Database models
│   ├── views.py                    # Web views and API viewsets
│   ├── serializers.py              # REST API serializers
│   ├── admin.py                    # Django admin configuration
│   ├── services.py                 # Configuration deployment services
│   ├── urls.py                     # App URL configuration
│   ├── templates/                  # HTML templates
│   └── management/commands/        # Django management commands
├── manage.py                       # Django management script
└── requirements.txt                # Python dependencies
```

## Models

### RaspberryPi
- Stores Raspberry Pi information (name, IP, location, status)
- One-to-many relationship with meters and configurations

### MeterDevice
- Stores meter device information (name, model, address, location)
- **Enhanced Meter Models**: Supports both predefined models (LG6400, LG+5220, etc.) and custom models
- **Smart Input**: Admin interface provides autocomplete with existing models and allows adding new ones
- Linked to a specific Raspberry Pi

### SystemConfiguration
- Stores system configuration parameters for each Raspberry Pi
- Includes settings like reading intervals, ports, MQTT settings, etc.

### ConfigurationDeployment
- Tracks deployment history and status
- Monitors successful/failed deployments

## Configuration Files Generated

### device_config.json
```json
[
  {
    "meter_name": "EB INCOMER",
    "meter_address": 1,
    "meter_model": "LG6400",
    "location": "SP3 PH",
    "pi_ip": "172.20.10.4",
    "pi_name": "SP Block"
  },
  {
    "meter_name": "SP3",
    "meter_address": 2,
    "meter_model": "LG+5220",
    "location": "SP3 PH",
    "pi_ip": "172.20.10.4",
    "pi_name": "SP Block"
  }
]
```

### config.json
```json
{
  "SIMULATION_MODE": false,
  "READING_INTERVAL": 30,
  "INTER_DEVICE_DELAY": 0.1,
  "PORT": "/dev/ttyUSB0",
  "ENABLE_MQTT": false,
  "ENABLE_RTC": true,
  "LOG_LEVEL": "INFO"
}
```

## Installation and Setup

1. **Install dependencies:**
   ```bash
   pip install django djangorestframework requests paramiko
   ```

2. **Run migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create superuser:**
   ```bash
   python manage.py createsuperuser
   ```

4. **Load sample data:**
   ```bash
   python manage.py load_sample_data
   ```

5. **Configure SSH settings:**
   Edit `device_config_manager/settings.py` and update:
   ```python
   PI_SSH_USERNAME = 'pi'
   PI_SSH_PASSWORD = 'your_pi_password'
   PI_CONFIG_PATH = '/home/pi/meter_config'
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

## Usage

### Web Interface

1. **Dashboard** (`/`): Overview of all Raspberry Pis and recent deployments
2. **Pi Details** (`/pi/<id>/`): Detailed view of a specific Raspberry Pi with its meters and configurations
3. **Meters** (`/meters/`): List of all meter devices across all Raspberry Pis
4. **Admin** (`/admin/`): Django admin interface for advanced management

### REST API

- **Raspberry Pis**: `/api/pis/`
- **Meters**: `/api/meters/`
- **System Configs**: `/api/system-configs/`
- **Deployments**: `/api/deployments/`

#### API Examples

**Get all Raspberry Pis:**
```bash
curl http://localhost:8000/api/pis/
```

**Deploy device configuration:**
```bash
curl -X POST http://localhost:8000/api/pis/1/deploy_device_config/
```

**Get device_config.json for a Pi:**
```bash
curl http://localhost:8000/api/pis/1/device_config_json/
```

**Test Pi connection:**
```bash
curl -X POST http://localhost:8000/api/pis/1/test_connection/
```

### Configuration Deployment

The system can deploy configurations to Raspberry Pis via SSH. The deployment service:

1. Connects to the Raspberry Pi via SSH
2. Creates the configuration directory if it doesn't exist
3. Uploads the JSON configuration files
4. Tracks deployment status and errors

**Deployment Types:**
- **Device Config Only**: Deploys only device_config.json
- **System Config Only**: Deploys only config.json
- **Both**: Deploys both configuration files

## Admin Interface

Access the admin interface at `/admin/` with your superuser credentials:

- **Raspberry Pis**: Manage Pi devices, activate/deactivate
- **Meter Devices**: Add/edit meter configurations
- **System Configurations**: Configure system parameters
- **Configuration Deployments**: View deployment history and status

## Management Commands

**Load sample data:**
```bash
python manage.py load_sample_data
```

This creates sample Raspberry Pi, meters, and system configuration based on the provided JSON examples.

## Authentication

- Web interface uses Django session authentication
- REST API supports both session and basic authentication
- All API endpoints require authentication by default

## Logging

The application logs deployment activities and errors to:
- Console output
- `device_manager.log` file

## Security Considerations

1. **SSH Credentials**: Store SSH credentials securely, consider using key-based authentication
2. **HTTPS**: Use HTTPS in production
3. **Database**: Use PostgreSQL or MySQL in production instead of SQLite
4. **Secret Key**: Change the Django secret key in production
5. **Debug**: Set `DEBUG = False` in production

## Customization

### Adding New Meter Models

Edit `device_manager/models.py` and add to the `METER_MODELS` choices:

```python
METER_MODELS = [
    ('LG6400', 'LG6400'),
    ('LG+5220', 'LG+5220'),
    ('LG+5310', 'LG+5310'),
    ('NEW_MODEL', 'New Model'),  # Add here
]
```

### Custom Deployment Logic

Override methods in `device_manager/services.py` to customize deployment behavior:

```python
class ConfigurationDeploymentService:
    def _deploy_file_to_pi(self, pi_ip, filename, content):
        # Custom deployment logic here
        pass
```

## Troubleshooting

### SSH Connection Issues
- Verify SSH credentials in settings.py
- Ensure SSH is enabled on Raspberry Pi
- Check network connectivity to Pi IP addresses

### Permission Errors
- Ensure proper file permissions on Raspberry Pi
- Verify user has write access to config directory

### API Authentication
- Use session authentication for web requests
- Include CSRF token for POST requests from web interface

## License

This project is open source and available under the MIT License.
