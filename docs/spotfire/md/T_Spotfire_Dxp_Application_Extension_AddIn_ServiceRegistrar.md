# AddInServiceRegistrar Class

| AddInServiceRegistrar Class | Spotfire 15.1 API Reference |
| --- | --- |
This class is used when overriding one of the 

            RegisterGlobalServices, RegisterUserServices or RegisterAnalysisServices 

            methods.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInServiceRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class ServiceRegistrar : IServiceProvider
```

The AddInServiceRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetService](M_Spotfire_Dxp_Application_Extension_AddIn_ServiceRegistrar_GetService.md) | Gets the service object of the specified type, or null. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [RegisterTService](M_Spotfire_Dxp_Application_Extension_AddIn_ServiceRegistrar_Register__1.md) | Registers a new service. |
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)[AddInRegisterGlobalServices(AddInServiceRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterGlobalServices.md)[AddInRegisterUserServices(AddInServiceRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterUserServices.md)[AddInRegisterAnalysisServices(AddInServiceRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterAnalysisServices.md)