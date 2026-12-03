# FileDataSourceFactoryGetFileFormatMatchCore Method

| FileDataSourceFactoryGetFileFormatMatchCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Override this method to return the file format match.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FileDataSourceFactory Class](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)