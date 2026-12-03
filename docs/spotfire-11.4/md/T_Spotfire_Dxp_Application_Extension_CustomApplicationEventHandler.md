# CustomApplicationEventHandler Class

| CustomApplicationEventHandler Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Base class for objects that monitor and react to major events in the application, such as when 
            a new instance of[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)has been created.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionCustomApplicationEventHandlerNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)