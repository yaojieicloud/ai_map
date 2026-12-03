# DataTypeGetRealObject Method

| DataTypeGetRealObject Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns the real object that should be deserialized, 

            rather than the object that the serialized stream specifies.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Object GetRealObject( StreamingContext context )
```

##### Parameters
contextType:System.Runtime.SerializationStreamingContextTheStreamingContextfrom which the 

            current object is deserialized.
##### Return Value
Type:ObjectReturns the actual object that is put into the graph.
##### Implements
IObjectReferenceGetRealObject(StreamingContext)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)