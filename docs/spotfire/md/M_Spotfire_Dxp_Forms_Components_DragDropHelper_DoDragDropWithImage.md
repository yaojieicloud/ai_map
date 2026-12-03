# DragDropHelperDoDragDropWithImage Method

| DragDropHelperDoDragDropWithImage Method | Spotfire 15.1 API Reference |
| --- | --- |
Performs drag and drop while displaying a provided image that is moved with the cursor.Namespace:[Spotfire.Dxp.Forms.Components](N_Spotfire_Dxp_Forms_Components.md)Assembly:Spotfire.Dxp.Forms (in Spotfire.Dxp.Forms.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DragDropEffects DoDragDropWithImage( Control sourceControl, IDataObject dataObject, DragDropEffects allowedEffects, Image image, Point hotSpot, float opacity )
```

##### Parameters
sourceControlType:System.Windows.FormsControlThe control that initiates the drag operation.dataObjectType:System.Windows.FormsIDataObjectThe data to drag.allowedEffectsType:System.Windows.FormsDragDropEffectsOne of theDragDropEffectsvalues.imageType:System.DrawingImageImage to show while dragging.hotSpotType:System.DrawingPointThe coordinate of the hot spot in image coordinates. 

            This is the point where the cursor will be. This point does not need to be within the image.

            For instance, if both X and Y are negative, the image will be displayed below and to the right

            of the cursor.opacityType:SystemSingleOverall opacity to use for the image. Valid values are in the range [0, 1.0], where 1.0 means totally opaque.
##### Return Value
Type:DragDropEffectsADragDropEffectsvalue that represents the final result.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DragDropHelper Class](T_Spotfire_Dxp_Forms_Components_DragDropHelper.md)[Spotfire.Dxp.Forms.Components Namespace](N_Spotfire_Dxp_Forms_Components.md)