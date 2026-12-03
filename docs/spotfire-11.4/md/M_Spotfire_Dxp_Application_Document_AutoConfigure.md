# DocumentAutoConfigure Method

| DocumentAutoConfigure Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Configures a newly created document with reasonable default

            values such as an initial page with a visualization on it and a filter

            panel containing default filters for all columns and hierarchies.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AutoConfigure()
```

## Remarks

---
This method is called when a document is created by the user, but the

            exact configuration produced is undefined and can change between versions.

            This method should only be called once. It implicitly calls[ApplyUserPreferences](M_Spotfire_Dxp_Application_Document_ApplyUserPreferences.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Document Class](T_Spotfire_Dxp_Application_Document.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)