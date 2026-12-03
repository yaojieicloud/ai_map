# VirtualColumnProducerCollectionAddNew Method

| VirtualColumnProducerCollectionAddNew Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new column producer.Namespace:[Spotfire.Dxp.Data.VirtualColumns](N_Spotfire_Dxp_Data_VirtualColumns.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[VirtualColumnProducerCollection Class](T_Spotfire_Dxp_Data_VirtualColumns_VirtualColumnProducerCollection.md)[Spotfire.Dxp.Data.VirtualColumns Namespace](N_Spotfire_Dxp_Data_VirtualColumns.md)