# RenderResultWriteTo Method

| RenderResultWriteTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Writes the PNG data to the specifiedoutputStream.

            If[IsValid](P_Spotfire_Dxp_Application_Visuals_RenderResult_IsValid.md)is false, nothing is done.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void WriteTo( Stream outputStream )
```

##### Parameters
outputStreamType:System.IOStreamThe output stream.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12
## See Also

---

##### Reference
[RenderResult Class](T_Spotfire_Dxp_Application_Visuals_RenderResult.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)