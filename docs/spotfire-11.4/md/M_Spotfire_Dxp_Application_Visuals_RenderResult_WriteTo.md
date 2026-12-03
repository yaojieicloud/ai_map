# RenderResultWriteTo Method

| RenderResultWriteTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Writes the PNG data to the specifiedoutputStream.

            If[IsValid](P_Spotfire_Dxp_Application_Visuals_RenderResult_IsValid.md)is false, nothing is done.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[RenderResult Class](T_Spotfire_Dxp_Application_Visuals_RenderResult.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)