# AuthConfig


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** |  | [optional] 
**http_auth** | **bool** |  | [optional] 
**relogin_after_session_loss** | **bool** |  | [optional] 
**logout_detection** | **bool** |  | [optional] 
**assume_successful_login** | **bool** |  | [optional] 
**verify_not_loggedin** | **bool** |  | [optional] 
**postpone_login_action** | **bool** |  | [optional] 
**warning_only_on_login_fail** | **bool** |  | [optional] 
**create_non_authenticated_session** | **bool** |  | [optional] 
**treat_failed_relogin_as_error** | **bool** |  | [optional] 
**restart_proxy_before_relogin** | **bool** |  | [optional] 
**template_login_macro** | **bool** |  | [optional] 
**denylist_single_password_forms** | **bool** |  | [optional] 
**denylist_multi_password_forms** | **bool** |  | [optional] 
**reset_cookies** | **bool** |  | [optional] 
**do_not_update_cookies_from_requests** | **bool** |  | [optional] 
**username_form** | **str** |  | [optional] 
**password_form** | **str** |  | [optional] 
**username_http** | **str** |  | [optional] 
**password_http** | **str** |  | [optional] 
**auto_logon_security** | **str** |  | [optional] 
**login_link_regex** | **str** |  | [optional] 
**logged_in_regex** | **str** |  | [optional] 
**logged_in_header_regex** | **str** |  | [optional] 
**session_loss_regex** | **str** |  | [optional] 
**session_loss_header_regex** | **str** |  | [optional] 
**logout_link_regex** | **str** |  | [optional] 
**logout_post_body_regex** | **str** |  | [optional] 
**canary_page** | **str** |  | [optional] 
**session_loss_on_canary_page_regex** | **str** |  | [optional] 
**session_loss_on_canary_page_header_regex** | **str** |  | [optional] 
**session_cookie_regex** | **str** |  | [optional] 
**session_cookie_lifespan** | **float** |  | [optional] 
**url_session_token_regex** | **str** |  | [optional] 
**post_session_token_regex** | **str** |  | [optional] 
**response_body_token_regex** | **str** |  | [optional] 
**second_response_body_token_regex** | **str** |  | [optional] 
**http_header_with_token_replacement** | **str** |  | [optional] 
**second_http_header_with_token_replacement** | **str** |  | [optional] 
**logout_detection_frequency** | **int** |  | [optional] 
**discovery_max_links** | **int** |  | [optional] 
**login_max_links** | **int** |  | [optional] 
**discovery_depth** | **int** |  | [optional] 
**login_depth** | **int** |  | [optional] 
**max_macro_relogin_attempts** | **int** |  | [optional] 
**discovery_prioritization** | **str** |  | [optional] 
**login_prioritization** | **str** |  | [optional] 
**remote_bootstrap_timeout_minutes** | **int** |  | [optional] 
**seed_link** | **str** |  | [optional] 
**discover_login_form** | **bool** |  | [optional] 
**use_browser_form_login** | **bool** |  | [optional] 
**use_single_browser** | **bool** |  | [optional] 
**ping_frequency** | **int** |  | [optional] 
**ping_url** | **str** |  | [optional] 
**redact_log_files** | **bool** |  | [optional] 
**scope_constraint_list** | [**List[ScopeConstraint]**](ScopeConstraint.md) |  | [optional] 
**http_auth_ext_list** | [**List[HttpAuthExt]**](HttpAuthExt.md) |  | [optional] 
**token_replacement_list** | [**List[TokenReplacement]**](TokenReplacement.md) |  | [optional] 
**hmac_config** | [**HmacConfig**](HmacConfig.md) |  | [optional] 
**oauth_config** | [**OauthConfig**](OauthConfig.md) |  | [optional] 
**msal_config** | [**MsalConfig**](MsalConfig.md) |  | [optional] 
**macro_file** | [**MacroFile**](MacroFile.md) |  | [optional] 
**web_service_auth_config** | [**WebServiceAuthConfig**](WebServiceAuthConfig.md) |  | [optional] 
**selenium_file** | [**SeleniumFile**](SeleniumFile.md) |  | [optional] 
**traffic_file** | [**TrafficFile**](TrafficFile.md) |  | [optional] 
**browser_form_login_config** | [**BrowserFormLoginConfig**](BrowserFormLoginConfig.md) |  | [optional] 
**one_time_password_config** | [**OneTimePasswordConfig**](OneTimePasswordConfig.md) |  | [optional] 
**oauth** | **bool** |  | [optional] 

## Example

```python
from appsecapi.models.auth_config import AuthConfig

# TODO update the JSON string below
json = "{}"
# create an instance of AuthConfig from a JSON string
auth_config_instance = AuthConfig.from_json(json)
# print the JSON string representation of the object
print(AuthConfig.to_json())

# convert the object into a dict
auth_config_dict = auth_config_instance.to_dict()
# create an instance of AuthConfig from a dict
auth_config_from_dict = AuthConfig.from_dict(auth_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


