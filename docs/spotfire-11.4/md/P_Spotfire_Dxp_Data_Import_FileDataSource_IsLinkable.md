# FileDataSourceIsLinkable Property

| FileDataSourceIsLinkable Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets a value indicating whether this instance supports linked data mode.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FileDataSource Class](T_Spotfire_Dxp_Data_Import_FileDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)