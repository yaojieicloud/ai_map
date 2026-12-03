# DataTypeGetRealObject Method

| DataTypeGetRealObject Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Returns the real object that should be deserialized, 

            rather than the object that the serialized stream specifies.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)