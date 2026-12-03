# DataRowReaderCreateReader Method (IDataReader, IListDataColumnProperties, ResultProperties)

| DataRowReaderCreateReader Method (IDataReader, IListDataColumnProperties, ResultProperties) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)from the givenIDataReader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataRowReader CreateReader( IDataReader reader, IList<DataColumnProperties> columnProperties, ResultProperties resultProperties )
```

##### Parameters
readerType:System.DataIDataReaderThe reader.columnPropertiesType:System.Collections.GenericIList[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)The column properties.resultPropertiesType:[Spotfire.Dxp.DataResultProperties](T_Spotfire_Dxp_Data_ResultProperties.md)The result properties.
##### Return Value
Type:[DataRowReader](T_Spotfire_Dxp_Data_DataRowReader.md)A newDataRowReaderinstance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataRowReader Class](T_Spotfire_Dxp_Data_DataRowReader.md)CreateReader Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)