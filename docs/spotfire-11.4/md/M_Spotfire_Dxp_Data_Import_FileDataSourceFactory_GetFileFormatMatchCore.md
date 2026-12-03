# FileDataSourceFactoryGetFileFormatMatchCore Method

| FileDataSourceFactoryGetFileFormatMatchCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Override this method to return the file format match.Namespace:[Spotfire.Dxp.Data.Import](N_Spotfire_Dxp_Data_Import.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[FileDataSourceFactory Class](T_Spotfire_Dxp_Data_Import_FileDataSourceFactory.md)[Spotfire.Dxp.Data.Import Namespace](N_Spotfire_Dxp_Data_Import.md)