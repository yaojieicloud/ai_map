# DataTypeFromImportReaderColumn Method

| DataTypeFromImportReaderColumn Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Converts the type of a column, from anIDataReader, to the

            DataType used in the Data Manager.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataType FromImportReaderColumn( IDataReader reader, int columnIndex )
```

##### Parameters
readerType:System.DataIDataReaderIDataReaderto get the data type from.columnIndexType:SystemInt32Index of the column.
##### Return Value
Type:[DataType](T_Spotfire_Dxp_Data_DataType.md)A data type, may beUndefinedornullif thereaderwas closed.
## Remarks

---
Note that this is not always possible to correctly determine the[DataType](T_Spotfire_Dxp_Data_DataType.md)from type since

            all the date and time types share the same representation type.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)