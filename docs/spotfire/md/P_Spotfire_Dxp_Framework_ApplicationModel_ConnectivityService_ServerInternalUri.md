# ConnectivityServiceServerInternalUri Property

| ConnectivityServiceServerInternalUri Property | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Gets the internal Uri of the Spotfire Server currently connected to.

            This should not be used when displaying links to the server, library or the Web Player. In that case use[ServerPublicUri](P_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService_ServerPublicUri.md)instead.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use ServerPublicUri instead.")] public Uri ServerInternalUri { get; }
```

##### Property Value
Type:Uri
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the client is not online. |

## Remarks

---
When executing the Web Player and Automation Services services this property will return the Uri using the back-end port of the Spotfire server.

            Because users/clients do not have access to this port, this property should not be used when displaying links to the server.
Also, in a clustered environment, this Uri might differ from the one configured as "Public Address" in the Spotfire Server. For this reason, this Uri might differ from the one in ServerPublicUri also in the client.

Always check if the client is online, using IsOnline, before using this function.

## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[ConnectivityService Class](T_Spotfire_Dxp_Framework_ApplicationModel_ConnectivityService.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)