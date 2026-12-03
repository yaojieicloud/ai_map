# FileDataSourceIsLinkable Property

| FileDataSourceIsLinkable Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets a value indicating whether this instance supports linked data mode.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public override bool IsLinkable { get; }
```

##### Property Value
Type:Booleantrueif this instance is linkable; otherwise,false.
## Remarks

---
A file data source is linkable if the origin is a file, not a stream.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FileDataSource Class](T_Spotfire_Dxp_Data_Import_FileDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)