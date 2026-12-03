# DataValueCursorCreateTransformedTOutput, TInput Method

| DataValueCursorCreateTransformedTOutput, TInput Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a transforming value cursor for a given column.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataValueCursor<TOutput> CreateTransformed<TOutput, TInput>( IDataColumn column, DataValueTransform<TInput, TOutput> transform )
```

##### Parameters
columnType:[Spotfire.Dxp.DataIDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The column.transformType:[Spotfire.Dxp.DataDataValueTransform](T_Spotfire_Dxp_Data_DataValueTransform_2.md)TInput,TOutputThe value transform.
##### Type Parameters
TOutputThe desired output value type.TInputThe actual value type.
##### Return Value
Type:[DataValueCursor](T_Spotfire_Dxp_Data_DataValueCursor_1.md)TOutputA value cursor.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueCursor Class](T_Spotfire_Dxp_Data_DataValueCursor.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)