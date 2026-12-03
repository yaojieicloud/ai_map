# DataReaderCreateReader Method (IDataReader, IListDataColumnProperties)

| DataReaderCreateReader Method (IDataReader, IListDataColumnProperties) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[DataReader](T_Spotfire_Dxp_Data_DataReader.md)from the givenIDataReader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataReader CreateReader( IDataReader reader, IList<DataColumnProperties> columnProperties )
```

##### Parameters
readerType:System.DataIDataReaderThe reader.columnPropertiesType:System.Collections.GenericIList[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)The column properties.
##### Return Value
Type:[DataReader](T_Spotfire_Dxp_Data_DataReader.md)A newDataReaderinstance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)CreateReader Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)