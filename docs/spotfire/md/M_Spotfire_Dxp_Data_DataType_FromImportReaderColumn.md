# DataTypeFromImportReaderColumn Method

| DataTypeFromImportReaderColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Converts the type of a column, from anIDataReader, to the

            DataType used in the Data Manager.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)