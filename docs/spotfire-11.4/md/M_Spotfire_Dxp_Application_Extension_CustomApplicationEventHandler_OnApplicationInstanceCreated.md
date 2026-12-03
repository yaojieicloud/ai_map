# CustomApplicationEventHandlerOnApplicationInstanceCreated Method

| CustomApplicationEventHandlerOnApplicationInstanceCreated Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Called when a new instance of the main application is created.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomApplicationEventHandler Class](T_Spotfire_Dxp_Application_Extension_CustomApplicationEventHandler.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)