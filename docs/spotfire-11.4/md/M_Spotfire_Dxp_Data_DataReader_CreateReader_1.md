# DataReaderCreateReader Method (IDataReader, IListDataColumnProperties)

| DataReaderCreateReader Method (IDataReader, IListDataColumnProperties) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a[DataReader](T_Spotfire_Dxp_Data_DataReader.md)from the givenIDataReader.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataReader Class](T_Spotfire_Dxp_Data_DataReader.md)CreateReader Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)