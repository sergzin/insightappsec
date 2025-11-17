# OauthConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**resource_owner_url** | **str** |  | [optional] 
**resource_server_url** | **str** |  | [optional] 
**authorization_server_url** | **str** |  | [optional] 
**client_id** | **str** |  | [optional] 
**client_scope** | **str** |  | [optional] 
**client_state** | **str** |  | [optional] 
**client_secret** | **str** |  | [optional] 
**redirect_uri** | **str** |  | [optional] 
**username** | **str** |  | [optional] 
**password** | **str** |  | [optional] 
**username_form** | **str** |  | [optional] 
**password_form** | **str** |  | [optional] 
**extension_grant** | **str** |  | [optional] 
**authorization_grant_type** | **str** |  | [optional] 
**never_do_basic_auth** | **bool** |  | [optional] 
**json_post_bodies** | **bool** |  | [optional] 
**oauth_custom_field_list** | [**List[OAuthCustomField]**](OAuthCustomField.md) |  | [optional] 

## Example

```python
from appsecapi.models.oauth_config import OauthConfig

# TODO update the JSON string below
json = "{}"
# create an instance of OauthConfig from a JSON string
oauth_config_instance = OauthConfig.from_json(json)
# print the JSON string representation of the object
print(OauthConfig.to_json())

# convert the object into a dict
oauth_config_dict = oauth_config_instance.to_dict()
# create an instance of OauthConfig from a dict
oauth_config_from_dict = OauthConfig.from_dict(oauth_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


