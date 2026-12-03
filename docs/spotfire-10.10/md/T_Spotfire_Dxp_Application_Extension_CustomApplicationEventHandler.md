# CustomApplicationEventHandler Class

| CustomApplicationEventHandler Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for objects that monitor and react to major events in the application, such as when 
            a new instance of[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)has been created.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionCustomApplicationEventHandlerNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class CustomApplicationEventHandler
```

The CustomApplicationEventHandler type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CustomApplicationEventHandler](M_Spotfire_Dxp_Application_Extension_CustomApplicationEventHandler__ctor.md) | Initializes a new instance of the CustomApplicationEventHandler class. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnApplicationInstanceCreated](M_Spotfire_Dxp_Application_Extension_CustomApplicationEventHandler_OnApplicationInstanceCreated.md) | Called when a new instance of the main application is created. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
For TIBCO Spotfire Web Player, one[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)instance is created for each
            analysis session that is opened.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)