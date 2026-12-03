# FileDataSourceCreateTempFile Method

| FileDataSourceCreateTempFile Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a temp file from the given stream. The file is stored in a dedicated temp directory,

            and is automatically deleted at a scheduled time.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static string CreateTempFile( Stream stream )
```

##### Parameters
streamType:System.IOStreamThe stream.
##### Return Value
Type:StringThe name of the temp file.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FileDataSource Class](T_Spotfire_Dxp_Data_Import_FileDataSource.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)