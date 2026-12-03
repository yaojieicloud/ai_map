# CustomApplicationEventHandlerOnApplicationInstanceCreated Method

| CustomApplicationEventHandlerOnApplicationInstanceCreated Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Called when a new instance of the main application is created.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomApplicationEventHandler Class](T_Spotfire_Dxp_Application_Extension_CustomApplicationEventHandler.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)