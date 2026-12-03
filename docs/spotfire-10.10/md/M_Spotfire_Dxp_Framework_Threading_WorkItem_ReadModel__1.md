# WorkItemReadModelTModel Method

| WorkItemReadModelTModel Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Allows reading the associated worker model in a thread-safe way.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool ReadModel<TModel>( Action<TModel> readAction ) where TModel : DocumentNode
```

##### Parameters
readActionType:SystemActionTModelThe read action delegate.
##### Type Parameters
TModelThe type of the worker model.
##### Return Value
Type:Booleantrueif the read values were still valid in the live document when the read transaction ended.
## Remarks

---
The document node argument passed to the read action can benull.

            The returned value is equivalent to the value returned by[IsResultValid](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsResultValid.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)