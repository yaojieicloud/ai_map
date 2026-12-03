# ExportResultPartGetStream Method

| ExportResultPartGetStream Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a stream for writing content to the part.Namespace:[Spotfire.Dxp.Application.Tools](N_Spotfire_Dxp_Application_Tools.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Stream GetStream()
```

##### Return Value
Type:StreamA stream to the content of the part.
## Remarks

---
The consumer of the stream is responsible of disposing it.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ExportResultPart Class](T_Spotfire_Dxp_Application_Tools_ExportResultPart.md)[Spotfire.Dxp.Application.Tools Namespace](N_Spotfire_Dxp_Application_Tools.md)