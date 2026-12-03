# TableCellTryGetImageData Method

| TableCellTryGetImageData Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the image displayed in the cell. The image is written in PNG format to the provided stream.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetImageData( Stream outputStream )
```

##### Parameters
outputStreamType:System.IOStreamThe stream to write output data to.
##### Return Value
Type:Booleantrueif the cell contains an image and it has been written to the provided stream. Otherwisefalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5
## See Also

---

##### Reference
[TableCell Class](T_Spotfire_Dxp_Application_Visuals_TableCell.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)