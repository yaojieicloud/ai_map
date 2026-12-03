# AddInOnUserServicesRegistered Method

| AddInOnUserServicesRegistered Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to lookup and access user services during the per-user startup 

            phase of the application.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected virtual void OnUserServicesRegistered( AddInServiceProvider serviceProvider )
```

##### Parameters
serviceProviderType:[Spotfire.Dxp.Application.ExtensionAddInServiceProvider](T_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider.md)An object that provides access to user services.
## Remarks

---
For TIBCO Spotfire Web Player, the distinction between global, user and analysis services

            is important. There is one user service instance per user, and it is shared between 

            all active analyses for that user.
This method is called after all user services for a given user have been registered with the application.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddIn Class](T_Spotfire_Dxp_Application_Extension_AddIn.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)