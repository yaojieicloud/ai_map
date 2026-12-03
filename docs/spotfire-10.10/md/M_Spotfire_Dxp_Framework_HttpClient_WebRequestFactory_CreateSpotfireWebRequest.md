# WebRequestFactoryCreateSpotfireWebRequest Method

| WebRequestFactoryCreateSpotfireWebRequest Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Creates aWebRequestusing the internal Spotfire HTTP client.Namespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use WebRequest.CreateHttp or WebRequest.CreateDefault to create requests to the Spotfire server API. For authentication to the server, register an API client and use OAuth2 authentication.")] public static WebRequest CreateSpotfireWebRequest( Uri uri )
```

##### Parameters
uriType:SystemUriThe URI for which to create the request.
##### Return Value
Type:WebRequestA newWebRequestfor the specificuri.
## Remarks

---
The returnedWebRequestmay not be type-cast into aHttpWebRequest.
## Version Information

---

##### 
Supported in: 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[WebRequestFactory Class](T_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory.md)[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)