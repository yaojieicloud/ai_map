# FileDataSourceFactoryGetFileFormatMatchCore Method

| FileDataSourceFactoryGetFileFormatMatchCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Override this method to return the file format match.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected abstract int GetFileFormatMatchCore( string fileName )
```

##### Parameters
fileNameType:SystemStringFile name.
##### Return Value
Type:Int32A value between 0 and 100 indicating the file format match,

            where 0 is no match and 100 is perfect match.
## Remarks

---
Implementations of this method must not throw any exceptions.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[FileDataSourceFactory Class](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)