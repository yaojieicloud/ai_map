# CustomApplicationEventHandlerOnApplicationInstanceCreated Method

| CustomApplicationEventHandlerOnApplicationInstanceCreated Method | Spotfire 15.1 API Reference |
| --- | --- |
Called when a new instance of the main application is created.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected virtual void OnApplicationInstanceCreated( AnalysisApplication application )
```

##### Parameters
applicationType:[Spotfire.Dxp.ApplicationAnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md)The new application instance.
## Remarks

---
A typical use of this override is to register event handlers for 

            the AnalysisApplication.DocumentChanged event. Such handlers can for 

            instance be used to add custom nodes to the document as it is opened.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomApplicationEventHandler Class](T_Spotfire_Dxp_Application_Extension_CustomApplicationEventHandler.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)