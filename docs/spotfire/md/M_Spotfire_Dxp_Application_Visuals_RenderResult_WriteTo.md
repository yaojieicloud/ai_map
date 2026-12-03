# RenderResultWriteTo Method

| RenderResultWriteTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Writes the PNG data to the specifiedoutputStream.

            If[IsValid](P_Spotfire_Dxp_Application_Visuals_RenderResult_IsValid.md)is false, nothing is done.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[RenderResult Class](T_Spotfire_Dxp_Application_Visuals_RenderResult.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)