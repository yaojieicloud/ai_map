# WebRequestFactoryRegisterSpotfireHost Method

| WebRequestFactoryRegisterSpotfireHost Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Registers the host part of theuriso that subsequent usage of the same host

            viaCreate(Uri)is done through the internal Spotfire client.Namespace:[Spotfire.Dxp.Framework.HttpClient](N_Spotfire_Dxp_Framework_HttpClient.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("This API will no longer be needed, since it is only used together with the now deprecated CreateSpotfireWebRequest.")] public static void RegisterSpotfireHost( Uri uri )
```

##### Parameters
uriType:SystemUriTheUrifor which to register the host.
## Version Information

---

##### 
Supported in: 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11Obsolete (compiler warning) in 10.10
## See Also

---

##### Reference
[WebRequestFactory Class](T_Spotfire_Dxp_Framework_HttpClient_WebRequestFactory.md)[Spotfire.Dxp.Framework.HttpClient Namespace](N_Spotfire_Dxp_Framework_HttpClient.md)