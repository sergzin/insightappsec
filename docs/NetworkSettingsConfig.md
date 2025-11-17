# NetworkSettingsConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**close_connection** | **bool** |  | [optional] 
**send_keep_alive_header** | **bool** |  | [optional] 
**pre_authenticate_basic_auth** | **bool** |  | [optional] 
**max_retries** | **int** |  | [optional] 
**max_response_size** | **int** |  | [optional] 
**max_url_length** | **int** |  | [optional] 
**max_javascipt_response_size** | **int** |  | [optional] 
**max_binary_response_size** | **int** |  | [optional] 
**resolve_timeout** | **int** |  | [optional] 
**connect_timeout** | **int** |  | [optional] 
**write_timeout** | **int** |  | [optional] 
**read_timeout** | **int** |  | [optional] 
**assume_disconnected_timeout** | **int** |  | [optional] 
**drip_delay_milli_seconds** | **int** |  | [optional] 
**max_consecutive_failures** | **int** |  | [optional] 
**max_unsuccessful_responses** | **int** |  | [optional] 
**max_wait_time** | **int** |  | [optional] 
**network_preferred_auth_scheme** | **str** |  | [optional] 
**use_secure_protocols** | **bool** |  | [optional] 
**secure_protocols** | **List[str]** |  | [optional] 

## Example

```python
from appsecapi.models.network_settings_config import NetworkSettingsConfig

# TODO update the JSON string below
json = "{}"
# create an instance of NetworkSettingsConfig from a JSON string
network_settings_config_instance = NetworkSettingsConfig.from_json(json)
# print the JSON string representation of the object
print(NetworkSettingsConfig.to_json())

# convert the object into a dict
network_settings_config_dict = network_settings_config_instance.to_dict()
# create an instance of NetworkSettingsConfig from a dict
network_settings_config_from_dict = NetworkSettingsConfig.from_dict(network_settings_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


