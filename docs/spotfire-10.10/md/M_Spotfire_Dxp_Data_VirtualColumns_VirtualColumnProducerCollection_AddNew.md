# VirtualColumnProducerCollectionAddNew Method

| VirtualColumnProducerCollectionAddNew Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new column producer.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public VirtualColumnProducer AddNew( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The type identifier of the producer to add.
##### Return Value
Type:[VirtualColumnProducer](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducer.md)The newly created column producer instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If there's no registered virtual column producer with the given id. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[VirtualColumnProducerCollection Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducerCollection.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)