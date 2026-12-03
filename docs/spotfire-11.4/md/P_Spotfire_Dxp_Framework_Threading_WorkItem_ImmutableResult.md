# WorkItemImmutableResult Property

| WorkItemImmutableResult Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the immutable result.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Object ImmutableResult { get; }
```

##### Property Value
Type:Object
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the immutable result has not been set. |

## Remarks

---
Since the document node input of a work item may be mutate at any stage, 

            the immutable result will only be guaranteed when[IsResultValid](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsResultValid.md)returnstrueand[IsCanceled](P_Spotfire_Dxp_Framework_Threading_WorkItem_IsCanceled.md)returns false.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)[WorkItemHasImmutableResult](P_Spotfire_Dxp_Framework_Threading_WorkItem_HasImmutableResult.md)[WorkItemSetImmutableResult(Object)](M_Spotfire_Dxp_Framework_Threading_WorkItem_SetImmutableResult.md)[Spotfire.Dxp.Framework.ThreadingWorkItemHandlerTItem](T_Spotfire_Dxp_Framework_Threading_WorkItemHandler_1.md)