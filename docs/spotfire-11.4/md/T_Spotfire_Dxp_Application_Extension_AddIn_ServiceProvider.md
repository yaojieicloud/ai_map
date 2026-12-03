# AddInServiceProvider Class

| AddInServiceProvider Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This class is used when overriding one of the 

            OnGlobalServiceRegistered, OnUserServicesRegistered or 

            OnAnalysisServicesRegistered methods.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInServiceProviderNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class ServiceProvider : IServiceProvider
```

The AddInServiceProvider type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetService(Type)](M_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider_GetService.md) | Gets the service object of the specified type, or null if no such service is available. |
|   | [GetServiceTService](M_Spotfire_Dxp_Application_Extension_AddIn_ServiceProvider_GetService__1.md) | Gets the service object of the specified type, or null if no such service is available. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Extension Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [GetServiceTService](M_Spotfire_Dxp_Framework_Services_Extensions_GetService__1.md) | Convenience generic extension method that calls GetService(Type) and casts the result.(Defined by[Extensions](T_Spotfire_Dxp_Framework_Services_Extensions.md).) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[AddInOnGlobalServicesRegistered(AddInServiceProvider)](M_Spotfire_Dxp_Application_Extension_AddIn_OnGlobalServicesRegistered.md)[AddInOnUserServicesRegistered(AddInServiceProvider)](M_Spotfire_Dxp_Application_Extension_AddIn_OnUserServicesRegistered.md)[AddInOnAnalysisServicesRegistered(AddInServiceProvider)](M_Spotfire_Dxp_Application_Extension_AddIn_OnAnalysisServicesRegistered.md)